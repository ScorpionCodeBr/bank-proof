"""Emulated independent-auditor role + publish-what-broke report.

ROADMAP v0.3 wants the pilot's daily publications checked by an
independent auditor, and a public "publish what broke" record. A real
auditor is an external actor this project does not control, so under
the "só nós e código" rule (2026-12-15) the *role* is emulated here
and labelled as such: an auditor key distinct from the bank key
co-signs each pilot day it can re-verify from the exported bundle
alone (``bankproof-pilot-bundle-v1``, round 275), records findings
for what broke (reconciliation breaks, open suspense, publication
gaps), and disputes any day it cannot re-verify (bad signature,
broken chain, reconciliation arithmetic that does not recompute,
suspense leaf that does not match the published balance). The
attestation is itself signed, so altering a verdict after the fact
breaks the auditor signature; ``verify_attestation`` is the stranger
check, optionally bound to the exact bundle fingerprint.

``publish_what_broke_report`` renders the public record from bundle +
attestation: every break, gap, resolution and dispute, with amounts,
or an explicit "nothing broke" — silence is never the report.

Honest limits: this auditor runs the same codebase in-process; it
rehearses the attestation/dispute/report machinery and the
separation of keys, not organisational independence. A real auditor
with its own implementation and liability is a deployment limit,
recorded, not a v1.0 gate. Synthetic data only.
"""
import hashlib
import json
from datetime import date

from .transparency import (KeyTransparencyLog, ed25519_publickey,
                           ed25519_sign, ed25519_verify)
from .verify import canonical_snapshot_hash, verify_snapshot

# Test-only signing key for the emulated auditor (never a real key),
# deliberately distinct from the pilot bank key.
_AUDITOR_SECRET = bytes(range(101, 133))
AUDITOR_KEY_ID = "auditor-emulated-key-1"
AUDITOR_NAME = "Synthetic Independent Auditor (EMULATED - NOT A REAL AUDITOR)"

# Published format constants (docs/19): the suspense leaf name and the
# demand-deposit leaf prefix are part of what a stranger reads.
SUSPENSE_LEAF = "liab:suspense-unallocated-spi-credits"
DEPOSIT_LEAF_PREFIX = "acct-"

ATTESTATION_FORMAT = "bankproof-auditor-attestation-v1"
_SIGNING_DOMAIN = b"bankproof-auditor-attestation-v1:"


def auditor_key_entry(published_at: int) -> dict:
    """The auditor's key-log entry (2-of-2 publication, as for banks)."""
    log = KeyTransparencyLog()
    return log.publish_key(
        AUDITOR_KEY_ID, ed25519_publickey(_AUDITOR_SECRET).hex(),
        ["bank", "auditor"], published_at)


def bundle_fingerprint(bundle: dict) -> str:
    """SHA-256 binding an attestation to one exact bundle."""
    hashes = [p["snapshot_hash"] for p in bundle["publications"]]
    blob = json.dumps({"format": bundle["format"], "hashes": hashes},
                      sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def _audit_day(pub: dict, prev_hash: str, prev_date: date | None,
               key_log: KeyTransparencyLog) -> dict:
    obj, leaves = pub["object"], pub["leaves"]
    findings = []
    verdict = verify_snapshot(obj, leaves=leaves, key_log=key_log)
    if verdict["verdict"] != "PASS":
        findings.append({"code": "VERIFY_FAILED",
                         "detail": "; ".join(verdict["failures"]) or
                         verdict["verdict"]})
    if canonical_snapshot_hash(obj) != pub["snapshot_hash"]:
        findings.append({"code": "HASH_MISMATCH",
                         "detail": "published snapshot_hash does not "
                                   "recompute from the object"})
    if obj.get("previous_snapshot_hash") != prev_hash:
        findings.append({"code": "CHAIN_BREAK",
                         "detail": "previous_snapshot_hash does not link "
                                   "to the prior publication"})
    rec = obj.get("reconciliation")
    if not isinstance(rec, dict):
        findings.append({"code": "RECONCILIATION_MISSING",
                         "detail": "no reconciliation block published"})
        rec = {}
    else:
        expect = (rec["spi_net_settlement"]
                  - rec["demand_deposits_delta"]
                  + rec["suspense_resolved"])
        if rec["unreconciled"] != expect:
            findings.append({"code": "ARITHMETIC_MISMATCH",
                             "detail": f"unreconciled {rec['unreconciled']} "
                                       f"!= spi_net - deposits_delta + "
                                       f"resolved = {expect}"})
        deposits = sum(v for k, v in leaves.items()
                       if k.startswith(DEPOSIT_LEAF_PREFIX))
        if deposits != rec["demand_deposits_total"]:
            findings.append({"code": "DEPOSITS_MISMATCH",
                             "detail": f"deposit leaves sum {deposits} != "
                                       f"published {rec['demand_deposits_total']}"})
        suspense_leaf = leaves.get(SUSPENSE_LEAF, 0)
        if suspense_leaf != rec["suspense_balance"]:
            findings.append({"code": "SUSPENSE_LEAF_MISMATCH",
                             "detail": f"suspense leaf {suspense_leaf} != "
                                       f"published balance "
                                       f"{rec['suspense_balance']}"})
        if rec["system_m1_emulated"] > 0:
            share = (rec["demand_deposits_total"] * 10000
                     // rec["system_m1_emulated"])
            if share != rec["m1_share_bps"]:
                findings.append({"code": "M1_SHARE_MISMATCH",
                                 "detail": f"m1_share_bps "
                                           f"{rec['m1_share_bps']} != "
                                           f"recomputed {share}"})
        day = date.fromisoformat(obj["timestamp"][:10])
        if prev_date is not None:
            gap = (day - prev_date).days - 1
            if gap != rec["publication_gap_days"]:
                findings.append({"code": "GAP_MISMATCH",
                                 "detail": f"published gap "
                                           f"{rec['publication_gap_days']} != "
                                           f"timestamp gap {gap}"})
        # Published-what-broke findings: visible, not disputable.
        if rec["unreconciled"] != 0:
            findings.append({"code": "RECONCILIATION_BREAK",
                             "detail": f"{rec['unreconciled']} minor units "
                                       f"settled via SPI unallocated; "
                                       f"parked in suspense"})
        if rec["suspense_balance"]:
            findings.append({"code": "SUSPENSE_OPEN",
                             "detail": f"suspense balance "
                                       f"{rec['suspense_balance']} minor units"})
        if rec["suspense_resolved"]:
            findings.append({"code": "SUSPENSE_RESOLVED",
                             "detail": f"{rec['suspense_resolved']} minor "
                                       f"units allocated to accounts"})
        if rec["publication_gap_days"]:
            findings.append({"code": "PUBLICATION_GAP",
                             "detail": f"{rec['publication_gap_days']} day(s) "
                                       f"with no publication before this one"})
    dispute_codes = {"VERIFY_FAILED", "HASH_MISMATCH", "CHAIN_BREAK",
                     "RECONCILIATION_MISSING", "ARITHMETIC_MISMATCH",
                     "DEPOSITS_MISMATCH", "SUSPENSE_LEAF_MISMATCH",
                     "M1_SHARE_MISMATCH", "GAP_MISMATCH"}
    if any(f["code"] in dispute_codes for f in findings):
        status = "DISPUTED"
    elif findings:
        status = "CO_SIGNED_WITH_FINDINGS"
    else:
        status = "CO_SIGNED"
    return {"snapshot_id": obj.get("snapshot_id"),
            "date": obj.get("timestamp", "")[:10],
            "snapshot_hash": pub["snapshot_hash"],
            "status": status, "findings": findings}


def audit_bundle(bundle: dict, *, audited_at: str | None = None) -> dict:
    """Audit a pilot bundle as the emulated independent auditor.

    Consumes only the bundle (key-log entry + objects + leaves +
    hashes) — never the publisher's internal state. Returns the
    signed attestation dict.
    """
    if bundle.get("format") != "bankproof-pilot-bundle-v1":
        raise ValueError("expected bankproof-pilot-bundle-v1 bundle")
    entry = bundle["key_log_entry"]
    key_log = KeyTransparencyLog()
    key_log.publish_key(entry["key_id"], entry["public_key"],
                        list(entry["published_by"]), entry["published_at"])
    days, prev_hash, prev_date = [], "00" * 32, None
    for pub in bundle["publications"]:
        day = _audit_day(pub, prev_hash, prev_date, key_log)
        days.append(day)
        prev_hash = pub["snapshot_hash"]
        prev_date = date.fromisoformat(pub["object"]["timestamp"][:10])
    if audited_at is None:
        audited_at = (bundle["publications"][-1]["object"]["timestamp"]
                      if bundle["publications"] else "1970-01-01T00:00:00Z")
    attestation = {
        "format": ATTESTATION_FORMAT,
        "emulated": True,
        "auditor": AUDITOR_NAME,
        "auditor_key_id": AUDITOR_KEY_ID,
        "auditor_public_key": ed25519_publickey(_AUDITOR_SECRET).hex(),
        "audited_at": audited_at,
        "bundle_fingerprint": bundle_fingerprint(bundle),
        "days": days,
        "summary": {s: sum(1 for d in days if d["status"] == s)
                    for s in ("CO_SIGNED", "CO_SIGNED_WITH_FINDINGS",
                              "DISPUTED")},
    }
    attestation["auditor_signature"] = ed25519_sign(
        _SIGNING_DOMAIN + _canonical(attestation), _AUDITOR_SECRET,
        ed25519_publickey(_AUDITOR_SECRET)).hex()
    return attestation


def _canonical(attestation: dict) -> bytes:
    body = {k: v for k, v in attestation.items()
            if k != "auditor_signature"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def verify_attestation(attestation: dict,
                       bundle: dict | None = None) -> dict:
    """Stranger check of an auditor attestation. Fail-closed."""
    failures = []
    if attestation.get("format") != ATTESTATION_FORMAT:
        failures.append("unknown attestation format")
    try:
        sig = bytes.fromhex(attestation["auditor_signature"])
        pub = bytes.fromhex(attestation["auditor_public_key"])
        if not ed25519_verify(sig, _SIGNING_DOMAIN + _canonical(attestation),
                              pub):
            failures.append("auditor signature does not verify")
    except (KeyError, ValueError, TypeError):
        failures.append("missing/malformed auditor signature or key")
    if bundle is not None:
        if attestation.get("bundle_fingerprint") != bundle_fingerprint(bundle):
            failures.append("attestation is not bound to this bundle")
        attested = [d["snapshot_hash"] for d in attestation.get("days", [])]
        published = [p["snapshot_hash"] for p in bundle["publications"]]
        if attested != published:
            failures.append("attested day hashes != bundle publications")
    return {"verdict": "FAILED" if failures else "PASS",
            "failures": failures}


def _brl(minor: int) -> str:
    sign = "-" if minor < 0 else ""
    minor = abs(minor)
    return f"{sign}R$ {minor // 100:,}.{minor % 100:02d}"


def publish_what_broke_report(bundle: dict, attestation: dict) -> str:
    """The public publish-what-broke record (Markdown, deterministic).

    Generated from the bundle + auditor attestation only, so what the
    public reads is exactly what a stranger can re-verify. Amounts in
    minor units (centavos) with BRL rendering; emulated throughout.
    """
    check = verify_attestation(attestation, bundle)
    lines = [
        "# Publish what broke — emulated pilot (synthetic, NOT a real bank)",
        "",
        f"Auditor: {attestation['auditor']}  ",
        f"Audited at: {attestation['audited_at']}  ",
        f"Bundle fingerprint: `{attestation['bundle_fingerprint']}`  ",
        f"Attestation stranger-check: **{check['verdict']}**"
        + (f" ({'; '.join(check['failures'])})" if check["failures"] else ""),
        "",
        f"Days audited: {len(attestation['days'])} — "
        f"co-signed {attestation['summary']['CO_SIGNED']}, "
        f"co-signed with findings "
        f"{attestation['summary']['CO_SIGNED_WITH_FINDINGS']}, "
        f"disputed {attestation['summary']['DISPUTED']}.",
        "",
    ]
    broke = [d for d in attestation["days"] if d["findings"]]
    if not broke:
        lines += ["## What broke", "",
                  "Nothing broke in this period: every day reconciled, "
                  "no suspense was opened, no publication day was "
                  "skipped, and the auditor disputed nothing. This "
                  "statement is published explicitly; silence is never "
                  "the report.", ""]
    else:
        lines += ["## What broke", ""]
        recs = {p["object"]["snapshot_id"]:
                p["object"].get("reconciliation", {})
                for p in bundle["publications"]}
        for day in broke:
            lines.append(f"### {day['date']} — {day['status']}")
            for f in day["findings"]:
                lines.append(f"- **{f['code']}**: {f['detail']}")
            rec = recs.get(day["snapshot_id"], {})
            if rec.get("unreconciled"):
                lines.append(
                    f"- Unreconciled amount: {rec['unreconciled']:,} minor "
                    f"units ({_brl(rec['unreconciled'])}); suspense "
                    f"balance after the day: "
                    f"{rec['suspense_balance']:,} minor units "
                    f"({_brl(rec['suspense_balance'])}), held in the "
                    f"named suspense leaf inside the committed "
                    f"liabilities tree — visible to any verifier, "
                    f"never absorbed silently.")
            if rec.get("suspense_resolved"):
                lines.append(
                    f"- Resolution: {rec['suspense_resolved']:,} minor "
                    f"units ({_brl(rec['suspense_resolved'])}) allocated "
                    f"to deposit accounts and published the same day.")
            lines.append("")
    lines += [
        "## How to re-verify",
        "",
        "Take the exported bundle (`bankproof-pilot-bundle-v1`), "
        "recompute each day's canonical hash and Merkle-sum root from "
        "the leaves, check the bank Ed25519 signature under the "
        "published key, the hash chain across gaps, and the "
        "reconciliation arithmetic; then check the auditor signature "
        "over this attestation and its bundle fingerprint. The JS "
        "second implementation (`impl-js/`) does the bundle half "
        "independently.",
        "",
        "Emulated throughout: synthetic institution, emulated SPI/M1, "
        "emulated auditor role (same codebase, distinct key). A real "
        "institution, real SPI statement and organisationally "
        "independent auditor are deployment limits, not claims made "
        "here.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    from .pilot import run_and_export
    bundle = run_and_export()
    attestation = audit_bundle(bundle)
    print(publish_what_broke_report(bundle, attestation))


if __name__ == "__main__":
    main()
