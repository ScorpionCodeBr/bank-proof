"""Generate transparency cross-implementation vectors (Python reference).

Run from the repo root:
    PYTHONPATH=src python3 impl-js/generate_transparency_vectors.py
Writes impl-js/transparency-crosscheck.json. The JavaScript test
(impl-js/test.mjs) runs impl-js/transparency.mjs on every case and
must reproduce the Python entry hashes, STH roots and signatures
byte-for-byte (Ed25519 is deterministic), inclusion/consistency
proofs and verdicts, role/key/history/lint outcomes and the
archivist scenario, including refusals and error names;
disagreement is a bug, publicly. Synthetic hashes and test keys
only; no bank data.
"""
import hashlib
import json
from pathlib import Path

from bankproof.transparency import (
    Archivist,
    KeyTransparencyLog,
    MirrorKeyRegistry,
    MirrorReceipt,
    TransparencyLog,
    check_history_status,
    declare_roles,
    ed25519_publickey,
    ed25519_sign,
    ed25519_verify,
    history_verdict,
    lint_snapshot,
    sign_mirror_receipt,
    snapshot_key_status,
    verify_mirror_receipt,
)

# RFC 8032 section 7.1, TEST 1 (Josefsson & Moeller, 2017).
RFC_SECRET = "9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60"
RFC_PUBLIC = "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a"
RFC_SIGNATURE = (
    "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
    "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b")

SEED_HEX = "000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f"
BASE_TS = 1_700_000_000
VERDICTS = ["PASS", "PASS", "FAIL", "PASS", "INCOMPLETE",
            "PASS", "BUFFER_BREACH", "PASS", "PASS"]


def snap_hash(i: int) -> str:
    return hashlib.sha256(f"synthetic-snapshot-{i}".encode()).hexdigest()


def outcome(fn):
    """Run fn; record its JSON-able result or the error name."""
    try:
        return {"result": fn()}
    except Exception as exc:  # noqa: BLE001 - recording the refusal
        # KeyError str() adds repr quotes; record the bare message.
        message = exc.args[0] if isinstance(exc, KeyError) else str(exc)
        return {"error": type(exc).__name__, "message": message}


def log_vectors():
    log = TransparencyLog(bytes.fromhex(SEED_HEX))
    sths = [log.signed_tree_head(BASE_TS).to_dict()]  # empty log
    entries = []
    for i in range(9):
        entry = log.append(snap_hash(i), BASE_TS + i * 3600, VERDICTS[i])
        entries.append(entry.to_dict())
        sths.append(log.signed_tree_head(BASE_TS + 100_000 + i).to_dict())
    roots = [bytes.fromhex(s["root_hash"]) for s in sths]

    inclusion = []
    for size in range(1, 10):
        prefix = TransparencyLog(bytes.fromhex(SEED_HEX))
        for i in range(size):
            prefix.append(snap_hash(i), BASE_TS + i * 3600, VERDICTS[i])
        for index in sorted({0, size // 2, size - 1}):
            proof = prefix.inclusion_proof(index)
            inclusion.append({
                "tree_size": size, "index": index,
                "leaf_hash": prefix.entries[index].entry_hash.hex(),
                "proof": [[h, left] for h, left in proof],
                "root_hash": roots[size].hex(),
                "expected": TransparencyLog.verify_inclusion(
                    prefix.entries[index].entry_hash, index, size,
                    proof, roots[size]),
            })
    # Negative inclusion cases on the 9-entry log, index 3.
    proof3 = log.inclusion_proof(3)
    leaf3 = log.entries[3].entry_hash
    tampered = [("00" * 32, proof3[0][1])] + proof3[1:]
    negatives = [
        ("wrong_index", 4, proof3),
        ("flipped_sides", 3, [(h, not left) for h, left in proof3]),
        ("truncated", 3, proof3[:-1]),
        ("extended", 3, proof3 + [("11" * 32, False)]),
        ("tampered_sibling", 3, tampered),
        ("malformed_sibling", 3, [("zz" * 32, proof3[0][1])] + proof3[1:]),
        ("index_out_of_range", 9, proof3),
    ]
    inclusion_negatives = [{
        "name": name, "tree_size": 9, "index": index,
        "leaf_hash": leaf3.hex(),
        "proof": [[h, left] for h, left in proof],
        "root_hash": roots[9].hex(),
        "expected": TransparencyLog.verify_inclusion(
            leaf3, index, 9, proof, roots[9]),
    } for name, index, proof in negatives]

    consistency = []
    for first in range(1, 10):
        for second in range(first, 10):
            proof = log.consistency_proof(first, second)
            consistency.append({
                "first_size": first, "second_size": second,
                "proof": proof,
                "first_root": roots[first].hex(),
                "second_root": roots[second].hex(),
                "expected": TransparencyLog.verify_consistency(
                    roots[first], roots[second], first, second, proof),
            })
    fork_proof = log.consistency_proof(4, 9)
    consistency_negatives = [
        {"name": "tampered_node", "first_size": 4, "second_size": 9,
         "proof": ["00" * 32] + fork_proof[1:],
         "first_root": roots[4].hex(), "second_root": roots[9].hex()},
        {"name": "fork_second_root", "first_size": 4, "second_size": 9,
         "proof": fork_proof,
         "first_root": roots[4].hex(),
         "second_root": hashlib.sha256(b"fork").hexdigest()},
        {"name": "extra_node", "first_size": 4, "second_size": 9,
         "proof": fork_proof + ["22" * 32],
         "first_root": roots[4].hex(), "second_root": roots[9].hex()},
        {"name": "malformed_node", "first_size": 4, "second_size": 9,
         "proof": ["zz" * 32] + fork_proof[1:],
         "first_root": roots[4].hex(), "second_root": roots[9].hex()},
        {"name": "equal_sizes_different_roots", "first_size": 5,
         "second_size": 5, "proof": [],
         "first_root": roots[5].hex(), "second_root": roots[6].hex()},
    ]
    for case in consistency_negatives:
        case["expected"] = TransparencyLog.verify_consistency(
            bytes.fromhex(case["first_root"]),
            bytes.fromhex(case["second_root"]),
            case["first_size"], case["second_size"], case["proof"])

    return {
        "seed_hex": SEED_HEX,
        "public_key": log.public_key.hex(),
        "inputs": [{"snapshot_hash": snap_hash(i),
                    "timestamp": BASE_TS + i * 3600,
                    "verdict": VERDICTS[i]} for i in range(9)],
        "sth_timestamps": [BASE_TS] + [BASE_TS + 100_000 + i
                                       for i in range(9)],
        "entries": entries, "sths": sths,
        "inclusion": inclusion,
        "inclusion_negatives": inclusion_negatives,
        "consistency": consistency,
        "consistency_negatives": consistency_negatives,
    }


def role_vectors():
    cases = [
        ("single_bank", "bank-a", ["bank"]),
        ("two_roles_conflict_declared", "op-a", ["log_operator", "archivist"]),
        ("bank_and_archivist", "bank-a", ["bank", "archivist"]),
        ("three_roles", "x", ["bank", "auditor", "supervisor"]),
        ("duplicate_role", "x", ["auditor", "auditor"]),
        ("unknown_role", "x", ["bank", "archvist"]),
        ("empty_institution", "", ["bank"]),
    ]
    return [{"name": n, "institution": inst, "roles": roles,
             "expected": outcome(lambda i=inst, r=roles:
                                 declare_roles(i, r))}
            for n, inst, roles in cases]


def key_vectors():
    """Stateful scenario; JS replays the same steps in order."""
    log = KeyTransparencyLog()
    pub = "ab" * 32
    steps = []

    def step(name, fn):
        steps.append({"name": name, "expected": outcome(fn)})

    step("publish_not_2of2", lambda: log.publish_key(
        "key-1", pub, ["bank"], BASE_TS))
    step("publish_ok", lambda: dict(log.publish_key(
        "key-1", pub, ["auditor", "bank"], BASE_TS)))
    step("check_before_publication",
         lambda: list(log.check_key("key-1", BASE_TS - 1)))
    step("check_active", lambda: list(log.check_key("key-1", BASE_TS + 60)))
    step("check_rotation_overdue", lambda: list(log.check_key(
        "key-1", BASE_TS + 91 * 86400)))
    step("check_unknown", lambda: list(log.check_key("nope", BASE_TS)))
    step("republish_active_id", lambda: log.publish_key(
        "key-1", "cd" * 32, ["bank", "auditor"], BASE_TS + 10))
    step("revoke_by_supervisor", lambda: log.revoke_key(
        "key-1", "supervisor", "compromise", BASE_TS + 100))
    step("revoke_ok", lambda: dict(log.revoke_key(
        "key-1", "auditor", "compromise suspected", BASE_TS + 100)))
    step("check_revoked", lambda: list(log.check_key("key-1", BASE_TS + 200)))
    step("republish_revoked_id_resurrection", lambda: log.publish_key(
        "key-1", pub, ["bank", "auditor"], BASE_TS + 300))
    step("revoke_again_idempotent", lambda: dict(log.revoke_key(
        "key-1", "bank", "again", BASE_TS + 400)))
    step("revoke_unknown", lambda: log.revoke_key(
        "nope", "bank", "x", BASE_TS))
    step("publish_bad_public_key", lambda: log.publish_key(
        "key-2", "not-hex", ["bank", "auditor"], BASE_TS))
    return {"public_key": pub, "base_ts": BASE_TS, "steps": steps}


def snapshot_key_vectors():
    log = KeyTransparencyLog()
    log.publish_key("key-1", "ab" * 32, ["bank", "auditor"], BASE_TS)
    log.publish_key("key-old", "cd" * 32, ["bank", "auditor"],
                    BASE_TS - 100 * 86400)
    log.publish_key("key-revoked", "ef" * 32, ["bank", "auditor"], BASE_TS)
    log.revoke_key("key-revoked", "bank", "compromise", BASE_TS + 50)
    at = BASE_TS + 3600
    cases = [
        ("ok", {"key_id": "key-1", "key_revocation_checked_at": at - 60}),
        ("ok_at_4h_boundary",
         {"key_id": "key-1", "key_revocation_checked_at": at - 4 * 3600}),
        ("no_key_id", {"key_revocation_checked_at": at}),
        ("missing_checked_at", {"key_id": "key-1"}),
        ("stale_checked_at",
         {"key_id": "key-1", "key_revocation_checked_at": at - 4 * 3600 - 1}),
        ("future_checked_at",
         {"key_id": "key-1", "key_revocation_checked_at": at + 1}),
        ("boolean_checked_at",
         {"key_id": "key-1", "key_revocation_checked_at": True}),
        ("string_checked_at",
         {"key_id": "key-1", "key_revocation_checked_at": "recently"}),
        ("revoked_key",
         {"key_id": "key-revoked", "key_revocation_checked_at": at}),
        ("unknown_key",
         {"key_id": "nope", "key_revocation_checked_at": at}),
        ("rotation_overdue",
         {"key_id": "key-old", "key_revocation_checked_at": at}),
    ]
    return {"at": at, "cases": [
        {"name": n, "snapshot": snap,
         "expected": list(snapshot_key_status(snap, log, at))}
        for n, snap in cases]}


def history_vectors():
    now = BASE_TS + 12 * 3600
    target = snap_hash(0)

    def receipt(mid, kind, observed, ind_sup=True, ind_fund=True,
                snap=None, sig="aa" * 64):
        return {"mirror_id": mid, "mirror_kind": kind,
                "snapshot_hash": snap or target, "observed_at": observed,
                "signature_hex": sig,
                "independent_of_supervisor": ind_sup,
                "independent_of_fund_governor": ind_fund}

    cases = [
        ("independent_ledger", [receipt("ledger-1", "public_ledger",
                                        now - 3600)]),
        ("independent_archivist",
         [receipt("arch-1", "independent_archivist", now - 60)]),
        ("supervisor_only", [receipt("bcb-mirror", "supervisor", now - 60)]),
        ("not_independent_of_fund",
         [receipt("ledger-1", "public_ledger", now - 60, ind_fund=False)]),
        ("not_independent_of_supervisor",
         [receipt("ledger-1", "public_ledger", now - 60, ind_sup=False)]),
        ("outside_24h_window",
         [receipt("ledger-1", "public_ledger", now - 24 * 3600 - 1)]),
        ("at_window_boundary",
         [receipt("ledger-1", "public_ledger", now - 24 * 3600)]),
        ("future_receipt", [receipt("ledger-1", "public_ledger", now + 1)]),
        ("wrong_hash", [receipt("ledger-1", "public_ledger", now - 60,
                                snap=snap_hash(1))]),
        ("no_receipts", []),
        ("supervisor_plus_independent",
         [receipt("bcb-mirror", "supervisor", now - 60),
          receipt("ledger-1", "public_ledger", now - 120)]),
    ]
    out = []
    for name, receipts in cases:
        objs = [MirrorReceipt(r["mirror_id"], r["mirror_kind"],
                              r["snapshot_hash"], r["observed_at"],
                              r["signature_hex"],
                              r["independent_of_supervisor"],
                              r["independent_of_fund_governor"])
                for r in receipts]
        out.append({"name": name, "receipts": receipts,
                    "expected_status": list(
                        check_history_status(target, objs, now)),
                    "expected_verdict": history_verdict(target, objs, now)})
    errors = [
        ("unknown_mirror_kind", receipt("m", "Supervisor", now)),
        ("empty_signature", receipt("m", "public_ledger", now, sig="")),
        ("bad_snapshot_hash", receipt("m", "public_ledger", now, snap="zz")),
    ]
    error_cases = []
    for name, r in errors:
        error_cases.append({"name": name, "receipt": r, "expected": outcome(
            lambda r=r: MirrorReceipt(
                r["mirror_id"], r["mirror_kind"], r["snapshot_hash"],
                r["observed_at"], r["signature_hex"],
                r["independent_of_supervisor"],
                r["independent_of_fund_governor"]).mirror_id)})

    # Registry cases (round 269): only cryptographically verified
    # receipts count; kind/independence come from the registry.
    secret = bytes(range(32, 64))
    public_hex = ed25519_publickey(secret).hex()
    registrations = [
        {"mirror_id": "ledger-1", "mirror_kind": "public_ledger",
         "public_key": public_hex, "independent_of_supervisor": True,
         "independent_of_fund_governor": True,
         "registered_at": BASE_TS},
        {"mirror_id": "bcb-mirror", "mirror_kind": "supervisor",
         "public_key": public_hex, "independent_of_supervisor": True,
         "independent_of_fund_governor": True,
         "registered_at": BASE_TS},
        {"mirror_id": "arch-1", "mirror_kind": "independent_archivist",
         "public_key": public_hex, "independent_of_supervisor": True,
         "independent_of_fund_governor": False,
         "registered_at": BASE_TS},
        {"mirror_id": "ledger-revoked", "mirror_kind": "public_ledger",
         "public_key": public_hex, "independent_of_supervisor": True,
         "independent_of_fund_governor": True,
         "registered_at": BASE_TS},
    ]
    registry = MirrorKeyRegistry()
    for reg in registrations:
        registry.register_mirror(
            reg["mirror_id"], reg["mirror_kind"], reg["public_key"],
            reg["independent_of_supervisor"],
            reg["independent_of_fund_governor"], reg["registered_at"])
    registry.revoke_mirror("ledger-revoked", "compromise", now)

    def signed(mid, kind, observed, ind_sup=True, ind_fund=True,
               snap=None, key=secret):
        snap = snap or target
        sig = sign_mirror_receipt(mid, kind, snap, observed, key,
                                  ed25519_publickey(key))
        return receipt(mid, kind, observed, ind_sup, ind_fund,
                       snap=snap, sig=sig)

    registry_cases = [
        ("verified_independent",
         [signed("ledger-1", "public_ledger", now - 60)]),
        ("forged_placeholder",
         [receipt("ledger-1", "public_ledger", now - 60)]),
        ("wrong_key",
         [signed("ledger-1", "public_ledger", now - 60,
                 key=bytes(range(64, 96)))]),
        ("unknown_mirror",
         [signed("ghost", "public_ledger", now - 60)]),
        ("kind_upgrade",
         [signed("bcb-mirror", "public_ledger", now - 60)]),
        ("independence_upgrade",
         [signed("arch-1", "independent_archivist", now - 60,
                 ind_fund=True)]),
        ("supervisor_verified_not_independent",
         [signed("bcb-mirror", "supervisor", now - 60)]),
        ("revoked_mirror",
         [signed("ledger-revoked", "public_ledger", now - 60)]),
        ("before_registration",
         [signed("ledger-1", "public_ledger", BASE_TS - 1)]),
        ("bad_hex_signature",
         [receipt("ledger-1", "public_ledger", now - 60, sig="zz")]),
    ]
    registry_out = []
    for name, receipts in registry_cases:
        objs = [MirrorReceipt(r["mirror_id"], r["mirror_kind"],
                              r["snapshot_hash"], r["observed_at"],
                              r["signature_hex"],
                              r["independent_of_supervisor"],
                              r["independent_of_fund_governor"])
                for r in receipts]
        registry_out.append({
            "name": name, "receipts": receipts,
            "expected_verify": [list(verify_mirror_receipt(o, registry))
                                for o in objs],
            "expected_status": list(check_history_status(
                target, objs, now, registry=registry)),
            "expected_verdict": history_verdict(
                target, objs, now, registry=registry)})
    registry_errors = [
        ("reregister", outcome(lambda: registry.register_mirror(
            "ledger-1", "public_ledger", public_hex, True, True,
            BASE_TS)["mirror_id"])),
        ("revoke_unknown", outcome(lambda: registry.revoke_mirror(
            "ghost", "x", now)["mirror_id"])),
        ("register_bad_kind", outcome(lambda: MirrorKeyRegistry()
            .register_mirror("m", "Supervisor", public_hex, True, True,
                             BASE_TS)["mirror_id"])),
        ("register_bad_key", outcome(lambda: MirrorKeyRegistry()
            .register_mirror("m", "public_ledger", "zz", True, True,
                             BASE_TS)["mirror_id"])),
    ]
    return {"now": now, "snapshot_hash": target, "cases": out,
            "error_cases": error_cases,
            "registry": {"registrations": registrations,
                         "revocations": [
                             {"mirror_id": "ledger-revoked",
                              "reason": "compromise", "revoked_at": now}],
                         "cases": registry_out,
                         "error_cases": [
                             {"name": n, "expected": e}
                             for n, e in registry_errors]}}


def clean_snapshot(i, at):
    return {
        "snapshot_hash": snap_hash(i), "key_id": "key-1",
        "key_revocation_checked_at": at,
        "liabilities_merkle_root": "12" * 32,
        "liabilities_total_committed": 920_000_000,
        "timestamp": at, "bank": "synthetic-bank",
    }


def lint_vectors():
    at = BASE_TS + 3600
    log = KeyTransparencyLog()
    log.publish_key("key-1", "ab" * 32, ["bank", "auditor"], BASE_TS)
    cases = []
    clean = clean_snapshot(0, at)
    cases.append(("clean", clean))
    missing_hash = dict(clean)
    del missing_hash["snapshot_hash"]
    cases.append(("missing_snapshot_hash", missing_hash))
    cases.append(("bad_snapshot_hash",
                  {**clean, "snapshot_hash": "not-a-hash"}))
    cases.append(("supersedes_without_reason",
                  {**clean, "supersedes": snap_hash(9)}))
    cases.append(("reason_without_supersedes",
                  {**clean, "correction_reason": "typo"}))
    cases.append(("supersedes_bad_format",
                  {**clean, "supersedes": "xyz",
                   "correction_reason": "typo"}))
    bare = {"snapshot_hash": snap_hash(1)}
    cases.append(("bare_snapshot", bare))
    return {"at": at, "cases": [
        {"name": n, "snapshot": snap,
         "expected_findings": lint_snapshot(snap, log, at)}
        for n, snap in cases]}


def archivist_vectors():
    """Stateful scenario; JS replays the same steps in order. The
    injected verifier is verify_snapshot-shaped (round 271: the
    archivist passes key_log=/at=) and returns FAIL for snapshots
    flagged force_fail, PASS otherwise (both sides use the same
    stub). One step injects no verifier: the recorded verdict is
    INCOMPLETE, never PASS."""
    log = TransparencyLog(bytes.fromhex(SEED_HEX))
    key_log = KeyTransparencyLog()
    key_log.publish_key("key-1", "ab" * 32, ["bank", "auditor"], BASE_TS)
    arch = Archivist("archivist-a", log, key_log)
    steps = []

    def verify(snapshot, key_log=None, at=None):
        assert key_log is arch.key_log and at is not None
        return {"verdict": "FAIL" if snapshot.get("force_fail") else "PASS"}

    def accept(name, snapshot, ts, with_verify=True):
        steps.append({"name": name, "kind": "accept", "snapshot": snapshot,
                      "timestamp": ts, "with_verify": with_verify,
                      "expected": outcome(
                          lambda: arch.accept_snapshot(
                              snapshot, ts,
                              verify if with_verify else None))})

    at = BASE_TS + 3600
    accept("accept_pass", clean_snapshot(0, at), at)
    accept("accept_fail_verdict_published",
           {**clean_snapshot(1, at + 60), "force_fail": True}, at + 60)
    accept("duplicate_refused", clean_snapshot(0, at + 120), at + 120)
    accept("duplicate_uppercase_refused",
           {**clean_snapshot(0, at + 180),
            "snapshot_hash": snap_hash(0).upper()}, at + 180)
    no_hash = clean_snapshot(2, at + 240)
    del no_hash["snapshot_hash"]
    accept("missing_hash_refused_not_crash", no_hash, at + 240)
    accept("supersede_ok",
           {**clean_snapshot(3, at + 300), "supersedes": snap_hash(0),
            "correction_reason": "wrong total"}, at + 300)
    accept("supersede_already_superseded_refused",
           {**clean_snapshot(4, at + 360), "supersedes": snap_hash(0),
            "correction_reason": "again"}, at + 360)
    accept("supersede_unknown_refused",
           {**clean_snapshot(5, at + 420), "supersedes": snap_hash(99),
            "correction_reason": "ghost"}, at + 420)
    accept("accept_no_verifier_incomplete", clean_snapshot(6, at + 480),
           at + 480, with_verify=False)

    def inclusion(name, snap, proof_object, ok=True):
        steps.append({
            "name": name, "kind": "inclusion", "snapshot_hash": snap,
            "proof_object": proof_object, "stub_ok": ok,
            "expected": outcome(lambda: arch.inclusion_check(
                "acct-00001", 12345, {"stub": True}, snap, proof_object,
                lambda root, total, acct, bal, proof: ok))})

    good_object = {"snapshot_hash": snap_hash(3),
                   "liabilities_merkle_root": "12" * 32,
                   "liabilities_total_committed": 920_000_000}
    inclusion("inclusion_ok", snap_hash(3), good_object)
    inclusion("inclusion_stub_false", snap_hash(3), good_object, ok=False)
    inclusion("inclusion_not_in_log", snap_hash(42), good_object)
    inclusion("inclusion_object_mismatch", snap_hash(3),
              {**good_object, "snapshot_hash": snap_hash(1)})
    inclusion("inclusion_object_malformed", snap_hash(3),
              {"snapshot_hash": snap_hash(3)})

    dispute_box = {}

    def dispute_step(name, fn, record=None):
        def run():
            result = fn()
            if record:
                dispute_box[record] = result
            return dict(result)
        steps.append({"name": name, "kind": "dispute",
                      "expected": outcome(run)})

    dispute_step("register_dispute", lambda: arch.register_dispute(
        snap_hash(3), "inclusion", "claimant-7", at + 600), record="d1")
    dispute_step("register_unknown_type", lambda: arch.register_dispute(
        snap_hash(3), "vibes", "claimant-7", at + 660))
    dispute_step("resolve_dispute", lambda: arch.resolve_dispute(
        dispute_box["d1"], "Upheld", at + 720))
    dispute_step("resolve_again_refused", lambda: arch.resolve_dispute(
        dispute_box["d1"], "Dismissed", at + 780))
    steps.append({"name": "record_access", "kind": "access",
                  "expected": outcome(lambda: arch.record_access(
                      "guarantee_fund", "creditor_list_commitment",
                      snap_hash(3), at + 840))})
    return {"seed_hex": SEED_HEX, "base_ts": BASE_TS, "steps": steps,
            "final": {"entries": [e.to_dict() for e in log.entries],
                      "refusals": log.refusals,
                      "superseded": log.superseded,
                      "disputes": arch.disputes,
                      "access_register": arch.access_register}}


def main() -> None:
    # RFC 8032 TEST 1 must hold in the Python reference itself.
    secret = bytes.fromhex(RFC_SECRET)
    public = ed25519_publickey(secret)
    assert public.hex() == RFC_PUBLIC
    signature = ed25519_sign(b"", secret, public)
    assert signature.hex() == RFC_SIGNATURE
    assert ed25519_verify(signature, b"", public)
    assert not ed25519_verify(signature, b"x", public)

    out = {
        "rfc8032_test1": {"secret_key": RFC_SECRET, "public_key": RFC_PUBLIC,
                          "message_hex": "", "signature": RFC_SIGNATURE},
        "log": log_vectors(),
        "roles": role_vectors(),
        "keys": key_vectors(),
        "snapshot_key_status": snapshot_key_vectors(),
        "history": history_vectors(),
        "lint": lint_vectors(),
        "archivist": archivist_vectors(),
    }
    path = Path(__file__).with_name("transparency-crosscheck.json")
    path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {path.name}: entries {len(out['log']['entries'])}, "
          f"sths {len(out['log']['sths'])}, "
          f"inclusion {len(out['log']['inclusion'])}+"
          f"{len(out['log']['inclusion_negatives'])} neg, "
          f"consistency {len(out['log']['consistency'])}+"
          f"{len(out['log']['consistency_negatives'])} neg, "
          f"roles {len(out['roles'])}, key steps "
          f"{len(out['keys']['steps'])}, snapshot_key "
          f"{len(out['snapshot_key_status']['cases'])}, history "
          f"{len(out['history']['cases'])}+"
          f"{len(out['history']['error_cases'])} err, lint "
          f"{len(out['lint']['cases'])}, archivist steps "
          f"{len(out['archivist']['steps'])}")


if __name__ == "__main__":
    main()
