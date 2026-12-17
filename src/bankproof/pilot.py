"""Emulated v0.3 pilot: daily publication + SPI/M1 reconciliation.

This is the "só nós e código" version of the ROADMAP v0.3 Brazilian
pilot track: no real bank, no real Pix/SPI connection, no real M1
series. A synthetic institution publishes one signed proof object per
day on synthetic demand-deposit accounts; each day's Pix flows settle
through an emulated SPI reserve account, and the publication carries
the reconciliation the pilot promises to publish — including what did
*not* reconcile:

- ``spi_net_settlement``: net value that settled into the bank's
  reserve account that day (emulated SPI leg);
- ``demand_deposits_delta``: change in proven demand deposits;
- ``unreconciled``: ``spi_net - deposits_delta`` for the day. Zero on
  a clean day. A non-zero value is published, never absorbed silently:
  the amount sits in a named suspense leaf inside the liabilities tree
  (so the balance-sheet identity and the committed total still hold)
  until a later day allocates it to accounts, which is also published
  as a resolution;
- M1 share: the bank's proven demand deposits against an emulated
  system-wide M1 stock, so the daily M1 proxy of ROADMAP v1.0 can be
  rehearsed (share must stay within [0, 1]; deposits above the system
  stock would be a published inconsistency, not a rounding choice);
- publication gaps: a skipped day is detectable from the timestamps
  and is flagged in the report; the hash chain still links across it,
  so a gap cannot be disguised as continuity.

Every published object is verified the way a stranger would:
``verify_snapshot`` with the leaf list and the key-transparency log
(Ed25519 bank signature checked cryptographically), plus standalone
inclusion proofs for a sample of depositors, whose count/value is the
published coverage. All amounts are integer minor units (centavos).
Deterministic: same seed, same pilot, byte for byte.

Honest limits: flows, settlement, M1 stock, archivist receipt and the
anchor are emulated in-process (labelled as such in every object);
this proves the publication/reconciliation machinery, not that a real
core-banking extract or a real SPI statement would feed it cleanly.
That integration is a deployment limit, recorded, not a v1.0 gate.
"""
import hashlib
import random
from datetime import date, datetime, timedelta, timezone

from .merkle import MerkleSumTree, derive_account_id
from .transparency import KeyTransparencyLog, ed25519_publickey
from .verify import canonical_snapshot_hash, sign_snapshot, verify_inclusion, verify_snapshot

# Test-only signing key for the emulated pilot (never a real key).
_PILOT_SECRET = bytes(range(1, 33))
KEY_ID = "pilot-emulated-key-1"
BANK_NAME = "Synthetic Pilot Bank (EMULATED - NOT A REAL BANK)"

# Non-deposit liability classes carried as named aggregate leaves, so
# the committed tree total equals total liabilities while demand
# deposits stay separately reconcilable against SPI/M1.
OTHER_LIABILITIES = {
    "liab:time-deposits": 180_000_000_00,
    "liab:wholesale-funding": 90_000_000_00,
}
SUSPENSE_LEAF = "liab:suspense-unallocated-spi-credits"


def _salt(day: date) -> bytes:
    return hashlib.sha256(f"bankproof-pilot-salt:{day.isoformat()}".encode()).digest()


class EmulatedPilot:
    """One synthetic institution running the daily publication loop."""

    def __init__(self, *, seed: int = 20261215, n_accounts: int = 2_000,
                 start: date = date(2026, 12, 1),
                 system_m1: int = 40_000_000_000_00,
                 bank_name: str = BANK_NAME, key_id: str = KEY_ID,
                 secret: bytes = _PILOT_SECRET,
                 snapshot_id_prefix: str = "pilot",
                 equity: int = 60_000_000_00,
                 cet1: int = 50_000_000_00, tier1: int = 54_000_000_00,
                 total_capital: int = 58_000_000_00,
                 rwa: int = 400_000_000_00,
                 reserves: int = 150_000_000_00,
                 other_liabilities: dict | None = None,
                 net_cash_outflows_30d: int = 100_000_000_00,
                 required_stable_funding: int = 250_000_000_00):
        # Identity/balance-sheet parameters default to the single
        # pilot institution, byte-identically; the cross-bank form
        # (round 280) instantiates several emulated institutions
        # with distinct names, keys and sizes through them.
        self.bank_name = bank_name
        self.key_id = key_id
        self.secret = secret
        self.snapshot_id_prefix = snapshot_id_prefix
        self.cet1, self.tier1 = cet1, tier1
        self.total_capital, self.rwa = total_capital, rwa
        self.net_cash_outflows_30d = net_cash_outflows_30d
        self.required_stable_funding = required_stable_funding
        self.rng = random.Random(seed)
        self.start = start
        # Demand-deposit accounts (Pix-settled liabilities to prove).
        self.accounts: dict[str, int] = {}
        for i in range(n_accounts):
            self.accounts[f"acct-{i:05d}"] = self.rng.randint(0, 500_000_00)
        self.other = dict(other_liabilities or OTHER_LIABILITIES)
        self.suspense = 0
        self.equity = equity
        # Assets: SPI reserve account (moves with settlement) + loans.
        self.reserves = reserves
        deposits = sum(self.accounts.values())
        liabilities = deposits + sum(self.other.values())
        self.loans = liabilities + self.equity - self.reserves
        self.system_m1 = system_m1
        self.prev_hash = "00" * 32
        self.prev_deposits = deposits
        self.prev_day: date | None = None
        self.key_log = KeyTransparencyLog()
        published_at = int(datetime(start.year, start.month, start.day,
                                    tzinfo=timezone.utc).timestamp()) - 86400
        self.key_log.publish_key(
            self.key_id, ed25519_publickey(self.secret).hex(),
            ["bank", "auditor"], published_at)
        self.publications: list[dict] = []

    # -- one emulated day of Pix flows ---------------------------------
    def _pix_flows(self) -> int:
        """Apply the day's Pix in/out flows; return net deposit delta."""
        delta = 0
        for ref in self.accounts:
            if self.rng.random() < 0.30:  # active today
                flow = self.rng.randint(-20_000_00, 20_000_00)
                new = max(0, self.accounts[ref] + flow)
                delta += new - self.accounts[ref]
                self.accounts[ref] = new
        return delta

    def publish_day(self, day: date, *, unreconciled_credit: int = 0,
                    resolve_suspense: bool = False) -> dict:
        """Settle, reconcile and publish one day. Returns the report row.

        ``unreconciled_credit`` emulates value that settled via SPI but
        was not allocated to any deposit account that day (the classic
        reconciliation break); it is published and parked in suspense.
        ``resolve_suspense`` allocates the whole suspense balance to
        accounts the next day, published as a resolution.
        """
        deposits_before = sum(self.accounts.values())
        flow_delta = self._pix_flows()
        resolution = 0
        if resolve_suspense and self.suspense:
            resolution = self.suspense
            refs = sorted(self.accounts)
            share, rem = divmod(resolution, len(refs))
            for i, ref in enumerate(refs):
                self.accounts[ref] += share + (1 if i < rem else 0)
            self.suspense = 0
        deposits = sum(self.accounts.values())
        deposits_delta = deposits - deposits_before
        # SPI leg: settlement mirrors deposit flows; an unallocated
        # credit settles without a matching deposit movement.
        spi_net = flow_delta + unreconciled_credit
        self.reserves += spi_net
        self.suspense += unreconciled_credit
        unreconciled = spi_net - deposits_delta + resolution
        # System M1 drifts with the whole system's flows (emulated).
        self.system_m1 = max(deposits, int(self.system_m1 * (1 + self.rng.uniform(-0.002, 0.002))))

        leaves = dict(self.accounts)
        leaves.update(self.other)
        if self.suspense:
            leaves[SUSPENSE_LEAF] = self.suspense
        salt = _salt(day)
        tree = MerkleSumTree(leaves, snapshot_salt=salt)
        liabilities = tree.total
        assets = self.reserves + self.loans
        assert assets == liabilities + self.equity, "identity A = L + E"

        gap_days = 0 if self.prev_day is None else (day - self.prev_day).days - 1
        ts = f"{day.isoformat()}T23:00:00-03:00"
        epoch = int(datetime(day.year, day.month, day.day, 23, 0,
                             tzinfo=timezone(timedelta(hours=-3))).timestamp())
        obj = {
            "bank": self.bank_name,
            "snapshot_id": f"{self.snapshot_id_prefix}-{day.isoformat()}",
            "timestamp": ts,
            "currency": "BRL",
            "assets_total": assets,
            "liabilities_total": liabilities,
            "equity_total": self.equity,
            "cet1": self.cet1, "tier1": self.tier1,
            "total_capital": self.total_capital, "rwa": self.rwa,
            "total_exposure": assets,
            "hqla": self.reserves,
            "net_cash_outflows_30d": self.net_cash_outflows_30d,
            "available_stable_funding": liabilities,
            "required_stable_funding": self.required_stable_funding,
            "liabilities_merkle_root": tree.root_hex,
            "liabilities_total_committed": tree.total,
            "liabilities_leaf_count": len(leaves),
            "tree_depth": tree.tree_depth,
            "hash_function": "SHA-256",
            "encoding_version": 1,
            "key_id": self.key_id,
            "key_revocation_checked_at": epoch - 60,
            "snapshot_salt": salt.hex(),
            "k_anonymity": tree.k_anonymity,
            "privacy_floor_met": tree.privacy_floor_met,
            "coverage": {"coverage_count": 0, "coverage_value": 0},
            "previous_snapshot_hash": self.prev_hash,
            "bank_signature": None,
            "archivist_receipt": None,
            "anchor": {"method": "emulated-ledger (simulation)",
                       "anchored_at": ts},
            # Reconciliation block: committed in the canonical snapshot
            # hash (round 275), so the signature/chain cover it.
            "reconciliation": {
                "demand_deposits_total": deposits,
                "demand_deposits_delta": deposits_delta,
                "spi_net_settlement": spi_net,
                "unreconciled": unreconciled,
                "suspense_balance": self.suspense,
                "suspense_resolved": resolution,
                "system_m1_emulated": self.system_m1,
                "m1_share_bps": deposits * 10000 // self.system_m1,
                "publication_gap_days": gap_days,
                "emulated": True,
            },
        }
        # Depositor coverage: sample accounts verify inclusion standalone.
        sample = self.rng.sample(sorted(self.accounts), min(25, len(self.accounts)))
        cov_value = 0
        for ref in sample:
            proof = tree.inclusion_proof(ref)
            ok = verify_inclusion(tree.root_hex, tree.total,
                                  derive_account_id(ref, salt),
                                  self.accounts[ref], proof,
                                  leaf_count=len(leaves))
            assert ok, f"inclusion proof failed for {ref}"
            cov_value += self.accounts[ref]
        obj["coverage"] = {"coverage_count": len(sample),
                           "coverage_value": cov_value}
        obj["archivist_receipt"] = {
            "snapshot_hash": canonical_snapshot_hash(obj),
            "observed_at": ts,
        }
        # Anchor names what it anchors, or it can be replayed onto
        # any other snapshot (verifier caps unbound anchors).
        obj["anchor"]["snapshot_hash"] = canonical_snapshot_hash(obj)
        obj["bank_signature"] = sign_snapshot(obj, self.secret)
        verdict = verify_snapshot(obj, leaves=leaves, key_log=self.key_log)
        row = {
            "date": day.isoformat(),
            "snapshot_id": obj["snapshot_id"],
            "snapshot_hash": canonical_snapshot_hash(obj),
            "verdict": verdict["verdict"],
            "failures": verdict["failures"],
            **obj["reconciliation"],
            "coverage_count": len(sample),
            "object": obj,
            "leaves": leaves,
        }
        self.prev_hash = row["snapshot_hash"]
        self.prev_day = day
        self.publications.append(row)
        return row


def run_pilot(days: int = 30, *, seed: int = 20261215, n_accounts: int = 2_000,
              break_day: int = 10, resolve_day: int = 12,
              gap_day: int = 20) -> dict:
    """Run the emulated pilot loop end to end.

    Injects, by default, one reconciliation break (day ``break_day``:
    an SPI credit settles unallocated), its published resolution
    (``resolve_day``) and one skipped publication day (``gap_day``),
    so the report demonstrates the failure modes, not only the happy
    path. Set any of them to 0 to disable.
    """
    pilot = EmulatedPilot(seed=seed, n_accounts=n_accounts)
    rows = []
    for i in range(1, days + 1):
        if i == gap_day:
            continue  # no publication that day; flows still happen next day
        rows.append(pilot.publish_day(
            pilot.start + timedelta(days=i - 1),
            unreconciled_credit=1_234_567 if i == break_day else 0,
            resolve_suspense=(i == resolve_day),
        ))
    breaks = [r for r in rows if r["unreconciled"] != 0]
    return {
        "days_requested": days,
        "days_published": len(rows),
        "verdicts": {v: sum(1 for r in rows if r["verdict"] == v)
                     for v in ("PASS", "FAILED", "INCOMPLETE")},
        "reconciliation_breaks": [
            {"date": r["date"], "unreconciled": r["unreconciled"],
             "suspense_balance": r["suspense_balance"]} for r in breaks],
        "suspense_resolutions": [
            {"date": r["date"], "resolved": r["suspense_resolved"]}
            for r in rows if r["suspense_resolved"]],
        "publication_gaps": [
            {"date": r["date"], "gap_days": r["publication_gap_days"]}
            for r in rows if r["publication_gap_days"]],
        "final_m1_share_bps": rows[-1]["m1_share_bps"] if rows else None,
        "rows": rows,
    }


def export_bundle(report: dict, pilot: EmulatedPilot) -> dict:
    """JSON-serialisable bundle an independent verifier consumes.

    This is the v0.3 "stranger" artefact (round 275): the published
    key-log entry plus every day's proof object, leaf list and
    snapshot hash — everything needed to re-verify the whole chain
    without trusting the publisher's report. The JS second
    implementation verifies exactly this bundle
    (impl-js/pilot-crosscheck.json). Synthetic/emulated only.
    """
    entry = pilot.key_log.keys[pilot.key_id]
    return {
        "format": "bankproof-pilot-bundle-v1",
        "emulated": True,
        "key_log_entry": {
            "key_id": entry["key_id"],
            "public_key": entry["public_key"],
            "published_by": list(entry["published_by"]),
            "published_at": entry["published_at"],
        },
        "publications": [
            {"snapshot_hash": r["snapshot_hash"], "object": r["object"],
             "leaves": r["leaves"]}
            for r in report["rows"]
        ],
    }


def run_and_export(days: int = 12, *, seed: int = 20261215,
                   n_accounts: int = 120, break_day: int = 5,
                   resolve_day: int = 7, gap_day: int = 10,
                   **pilot_kwargs) -> dict:
    """Small deterministic pilot + bundle, for cross-check vectors.

    ``pilot_kwargs`` forwards EmulatedPilot identity/balance-sheet
    parameters (round 280 cross-bank fixture); defaults reproduce
    the single pilot institution byte-identically.
    """
    pilot = EmulatedPilot(seed=seed, n_accounts=n_accounts, **pilot_kwargs)
    rows = []
    for i in range(1, days + 1):
        if i == gap_day:
            continue
        rows.append(pilot.publish_day(
            pilot.start + timedelta(days=i - 1),
            unreconciled_credit=1_234_567 if i == break_day else 0,
            resolve_suspense=(i == resolve_day)))
    return export_bundle({"rows": rows}, pilot)


def main() -> None:
    report = run_pilot()
    print("BankProof v0.3 emulated pilot (synthetic; NOT a real bank)\n")
    print(f"{'date':<12}{'verdict':<11}{'deposits Δ':>16}{'SPI net':>16}"
          f"{'unreconciled':>15}{'M1 share':>10}")
    for r in report["rows"]:
        print(f"{r['date']:<12}{r['verdict']:<11}"
              f"{r['demand_deposits_delta']:>16,}{r['spi_net_settlement']:>16,}"
              f"{r['unreconciled']:>15,}{r['m1_share_bps'] / 100:>9.2f}%")
    print(f"\nPublished {report['days_published']}/{report['days_requested']} days; "
          f"verdicts {report['verdicts']}")
    print(f"Reconciliation breaks published: {report['reconciliation_breaks']}")
    print(f"Suspense resolutions: {report['suspense_resolutions']}")
    print(f"Publication gaps flagged: {report['publication_gaps']}")


if __name__ == "__main__":
    main()
