"""Generate verify_snapshot cross-implementation vectors (Python reference).

Run from the repo root:
    PYTHONPATH=src python3 impl-js/generate_snapshot_vectors.py
Writes impl-js/snapshot-crosscheck.json. The JavaScript test
(impl-js/test.mjs) runs verifySnapshot() on every case and must
reproduce the Python verdict and every per-check status; disagreement
between the two implementations is a bug, publicly. Synthetic data
only; the "bank" below does not exist.
"""
import copy
import json
from pathlib import Path

from datetime import datetime

from bankproof.merkle import MerkleSumTree, _group_root
from bankproof.transparency import KeyTransparencyLog, ed25519_publickey
from bankproof.verify import (
    canonical_snapshot_hash,
    sign_snapshot,
    verify_snapshot,
)

# Synthetic test-only signing keys (deterministic seeds, never real).
TEST_SECRET = bytes.fromhex("11" * 32)
OTHER_SECRET = bytes.fromhex("22" * 32)

SALT = bytes.fromhex("01" * 32)
BALANCES = {f"acct-{i:04d}": (i * 7919) % 100003 for i in range(40)}


def base_object(tree):
    obj = {
        "bank": "Synthetic Bank (EXAMPLE - NOT A REAL BANK)",
        "snapshot_id": "synthetic-snapshot-vectors-1",
        "timestamp": "2026-12-15T00:00:00-03:00",
        "currency": "BRL",
        "assets_total": tree.total + 8000000,
        "liabilities_total": tree.total,
        "equity_total": 8000000,
        "cet1": 6200000, "tier1": 6800000, "total_capital": 7800000,
        "rwa": 50000000, "total_exposure": 111500000,
        "hqla": 32000000, "net_cash_outflows_30d": 25000000,
        "available_stable_funding": 85000000,
        "required_stable_funding": 78000000,
        "liabilities_merkle_root": tree.root_hex,
        "liabilities_total_committed": tree.total,
        "liabilities_leaf_count": len(BALANCES),
        "tree_depth": tree.tree_depth,
        "hash_function": "SHA-256",
        "encoding_version": 1,
        "key_id": "synthetic-key-1",
        "snapshot_salt": SALT.hex(),
        "k_anonymity": tree.k_anonymity,
        "privacy_floor_met": tree.privacy_floor_met,
        "coverage": {"coverage_count": 0, "coverage_value": 0},
        "previous_snapshot_hash": "00" * 32,
        "bank_signature": "ab" * 64,
        "anchor": {"method": "synthetic-anchor",
                   "anchored_at": "2026-12-15T00:01:00-03:00"},
    }
    obj["archivist_receipt"] = {
        "snapshot_hash": canonical_snapshot_hash(obj),
        "observed_at": "2026-12-15T00:02:00-03:00",
    }
    obj["anchor"]["snapshot_hash"] = canonical_snapshot_hash(obj)
    return obj


def group_roots(tree):
    roots = []
    for group in tree._group_list:
        hashes = [h for _id, _ref, _bal, h in group]
        total = sum(bal for _id, _ref, bal, _h in group)
        roots.append({"hash": _group_root(hashes, total).hex(),
                      "sum": str(total)})
    return roots


def main():
    tree = MerkleSumTree(BALANCES, snapshot_salt=SALT)
    base = base_object(tree)
    roots = group_roots(tree)

    def variant(**changes):
        obj = copy.deepcopy(base)
        for key, value in changes.items():
            if value is ...:
                obj.pop(key, None)
            else:
                obj[key] = value
        return obj

    tampered_leaves = dict(BALANCES)
    tampered_leaves["acct-0001"] += 1
    bad_receipt = copy.deepcopy(base)
    bad_receipt["archivist_receipt"] = {
        "snapshot_hash": "00" * 32,
        "observed_at": "2026-12-15T00:02:00-03:00",
    }

    # (name, proof object, leaves or None, group_roots or None)
    cases = [
        ("complete-with-leaves", base, BALANCES, None),
        ("complete-with-group-roots", base, None, roots),
        ("no-data-incomplete", base, None, None),
        ("tampered-leaf-fails", base, tampered_leaves, None),
        ("empty-group-roots-fails", base, None, []),
        ("totals-mismatch-fails",
         variant(liabilities_total=base["liabilities_total"] + 1),
         BALANCES, None),
        ("missing-signature-incomplete",
         variant(bank_signature=None), BALANCES, None),
        ("malformed-signature-fails",
         variant(bank_signature="zz"), BALANCES, None),
        ("receipt-mismatch-fails", bad_receipt, BALANCES, None),
        ("missing-receipt-and-anchor-incomplete",
         variant(archivist_receipt=None, anchor=None), BALANCES, None),
        ("privacy-floor-mismatch-fails",
         variant(k_anonymity=8), BALANCES, None),
        ("unsupported-hash-stale-receipt-fails",
         variant(hash_function="SHA-512"), BALANCES, None),
        ("unsupported-encoding-stale-receipt-fails",
         variant(encoding_version=2), BALANCES, None),
        ("missing-field-stale-receipt-fails",
         variant(key_id=...), BALANCES, None),
        ("malformed-field-stale-receipt-fails",
         variant(tree_depth=-1), BALANCES, None),
        ("root-mismatch-fails",
         variant(liabilities_merkle_root="00" * 32), BALANCES, None),
    ]

    # --- key-log cases (round 268): Ed25519 bank signature verified
    # against the key-transparency log. The vector carries the log
    # contents; JS rebuilds a KeyTransparencyLog from them.
    at = int(datetime.fromisoformat(base["timestamp"]).timestamp())

    def signed(secret=TEST_SECRET, key_id="synthetic-key-1",
               checked_at=at - 60, **changes):
        obj = copy.deepcopy(base)
        obj["key_id"] = key_id
        if checked_at is ...:
            obj.pop("key_revocation_checked_at", None)
        else:
            obj["key_revocation_checked_at"] = checked_at
        obj.update(changes)
        obj["archivist_receipt"]["snapshot_hash"] = \
            canonical_snapshot_hash(obj)
        obj["anchor"]["snapshot_hash"] = canonical_snapshot_hash(obj)
        obj["bank_signature"] = sign_snapshot(obj, secret)
        return obj

    def key_log_spec(published_at=at - 86400, revoked=False):
        spec = {"keys": [{
            "key_id": "synthetic-key-1",
            "public_key": ed25519_publickey(TEST_SECRET).hex(),
            "published_by": ["bank", "auditor"],
            "published_at": published_at,
        }]}
        if revoked:
            spec["keys"][0].update({
                "revoked_by": "auditor",
                "revocation_reason": "compromise suspected (test)",
                "revoked_at": at - 3600})
        return spec

    def build_key_log(spec):
        if spec is None:
            return None
        log = KeyTransparencyLog()
        for k in spec["keys"]:
            log.publish_key(k["key_id"], k["public_key"],
                            k["published_by"], k["published_at"])
            if "revoked_by" in k:
                log.revoke_key(k["key_id"], k["revoked_by"],
                               k["revocation_reason"], k["revoked_at"])
        return log

    tampered = signed()
    tampered["assets_total"] += 1  # after signing: hash changes
    forged = signed()
    forged["bank_signature"] = "cd" * 64
    # (name, obj, leaves, group_roots, key_log_spec, at)
    key_cases = [
        ("signed-valid-key-log", signed(), BALANCES, None,
         key_log_spec(), at),
        ("signed-valid-key-log-derived-at", signed(), BALANCES, None,
         key_log_spec(), None),
        ("signed-no-key-log-not-checked", signed(), BALANCES, None,
         None, None),
        ("forged-signature-key-log-fails", forged, BALANCES, None,
         key_log_spec(), at),
        ("wrong-key-signature-key-log-fails",
         signed(secret=OTHER_SECRET), BALANCES, None, key_log_spec(), at),
        ("tampered-after-signing-key-log-fails", tampered, BALANCES,
         None, key_log_spec(), at),
        ("unknown-key-log-fails", signed(key_id="never-published"),
         BALANCES, None, key_log_spec(), at),
        ("revoked-key-log-fails", signed(), BALANCES, None,
         key_log_spec(revoked=True), at),
        ("key-published-after-snapshot-fails", signed(), BALANCES, None,
         key_log_spec(published_at=at + 3600), at),
        ("stale-revocation-check-fails",
         signed(checked_at=at - 5 * 3600), BALANCES, None,
         key_log_spec(), at),
        ("missing-revocation-check-fails", signed(checked_at=...),
         BALANCES, None, key_log_spec(), at),
        ("malformed-at-bool-fails", signed(), BALANCES, None,
         key_log_spec(), True),
    ]
    cases = [(n, o, l, g, None, None) for n, o, l, g in cases] + key_cases

    out_cases = []
    for name, obj, leaves, groots, kspec, case_at in cases:
        # Python takes int sums; the JSON vectors carry decimal
        # strings (u64-safe), which the JS verifier accepts.
        py_groots = None if groots is None else [
            {"hash": g["hash"], "sum": int(g["sum"])} for g in groots]
        result = verify_snapshot(obj, leaves=leaves, group_roots=py_groots,
                                 key_log=build_key_log(kspec), at=case_at)
        out_cases.append({
            "name": name,
            "proof_object": obj,
            "leaves": leaves,
            "group_roots": groots,
            "key_log": kspec,
            "at": case_at,
            "expected_verdict": result["verdict"],
            "expected_check_statuses": {
                k: v["status"] for k, v in result["checks"].items()},
        })

    out = {
        "note": "Generated by impl-js/generate_snapshot_vectors.py from "
                "the Python reference implementation. Synthetic data only.",
        "cases": out_cases,
    }
    path = Path(__file__).resolve().parent / "snapshot-crosscheck.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    verdicts = {}
    for c in out_cases:
        verdicts[c["expected_verdict"]] = verdicts.get(c["expected_verdict"], 0) + 1
    print(f"wrote {path} ({len(out_cases)} cases, verdicts {verdicts})")


if __name__ == "__main__":
    main()
