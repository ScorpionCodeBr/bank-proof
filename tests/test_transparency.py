"""Tests for the transparency log + archivist (R5).

RFC 8032 TEST 1, inclusion/consistency proofs bound to
(index, tree_size), role declaration, key transparency (no
resurrection of a revoked key_id), snapshot key status freshness,
mirror history, lint and archivist refusals. Synthetic hashes and
test keys only; no bank data.
"""
import hashlib

import pytest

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

BASE_TS = 1_700_000_000
SEED = bytes(range(32))


def snap_hash(i):
    return hashlib.sha256(f"synthetic-snapshot-{i}".encode()).hexdigest()


def make_log(n=9):
    log = TransparencyLog(SEED)
    for i in range(n):
        log.append(snap_hash(i), BASE_TS + i * 3600, "PASS")
    return log


def make_key_log():
    log = KeyTransparencyLog()
    log.publish_key("key-1", "ab" * 32, ["bank", "auditor"], BASE_TS)
    return log


def clean_snapshot(i, at):
    return {
        "snapshot_hash": snap_hash(i), "key_id": "key-1",
        "key_revocation_checked_at": at,
        "liabilities_merkle_root": "12" * 32,
        "liabilities_total_committed": 920_000_000,
        "timestamp": at, "bank": "synthetic-bank",
    }


def test_rfc8032_test1():
    # RFC 8032 section 7.1, TEST 1 (Josefsson & Moeller, 2017).
    secret = bytes.fromhex(
        "9d61b19deffd5a60ba844af492ec2cc44449c5697b326919703bac031cae7f60")
    public = ed25519_publickey(secret)
    assert public.hex() == (
        "d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a")
    signature = ed25519_sign(b"", secret, public)
    assert signature.hex() == (
        "e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155"
        "5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b")
    assert ed25519_verify(signature, b"", public)
    assert not ed25519_verify(signature, b"x", public)
    assert not ed25519_verify(bytes(64), b"", public)


def test_sth_signs_and_verifies():
    log = make_log(3)
    sth = log.signed_tree_head(BASE_TS + 100_000)
    assert sth.tree_size == 3
    assert sth.verify(log.public_key)
    other = TransparencyLog(bytes(reversed(range(32))))
    assert not sth.verify(other.public_key)


def test_inclusion_proofs_all_sizes_and_indices():
    for size in range(1, 10):
        log = make_log(size)
        root = log.signed_tree_head(BASE_TS).root_hash
        for index in range(size):
            proof = log.inclusion_proof(index)
            assert TransparencyLog.verify_inclusion(
                log.entries[index].entry_hash, index, size, proof, root)


def test_inclusion_proof_bound_to_index_and_length():
    log = make_log(9)
    root = log.signed_tree_head(BASE_TS).root_hash
    leaf = log.entries[3].entry_hash
    proof = log.inclusion_proof(3)
    assert TransparencyLog.verify_inclusion(leaf, 3, 9, proof, root)
    # Same proof presented at another index must not verify: sides
    # and length are derived from (index, tree_size), not trusted.
    assert not TransparencyLog.verify_inclusion(leaf, 4, 9, proof, root)
    flipped = [(h, not left) for h, left in proof]
    assert not TransparencyLog.verify_inclusion(leaf, 3, 9, flipped, root)
    assert not TransparencyLog.verify_inclusion(leaf, 3, 9, proof[:-1], root)
    assert not TransparencyLog.verify_inclusion(
        leaf, 3, 9, proof + [("11" * 32, False)], root)
    malformed = [("zz" * 32, proof[0][1])] + proof[1:]
    assert not TransparencyLog.verify_inclusion(leaf, 3, 9, malformed, root)
    assert not TransparencyLog.verify_inclusion(leaf, 9, 9, proof, root)
    assert not TransparencyLog.verify_inclusion(leaf, True, 9, proof, root)


def test_consistency_proofs_all_pairs_and_fork():
    log = make_log(9)
    roots = []
    prefix = TransparencyLog(SEED)
    for i in range(9):
        prefix.append(snap_hash(i), BASE_TS + i * 3600, "PASS")
        roots.append(prefix.signed_tree_head(BASE_TS).root_hash)
    for first in range(1, 10):
        for second in range(first, 10):
            proof = log.consistency_proof(first, second)
            assert TransparencyLog.verify_consistency(
                roots[first - 1], roots[second - 1], first, second, proof)
    proof = log.consistency_proof(4, 9)
    fork_root = hashlib.sha256(b"fork").digest()
    assert not TransparencyLog.verify_consistency(
        roots[3], fork_root, 4, 9, proof)
    assert not TransparencyLog.verify_consistency(
        roots[3], roots[8], 4, 9, ["00" * 32] + proof[1:])
    assert not TransparencyLog.verify_consistency(
        roots[3], roots[8], 4, 9, proof + ["22" * 32])
    assert not TransparencyLog.verify_consistency(
        roots[3], roots[8], 4, 9, ["zz" * 32] + proof[1:])


def test_declare_roles():
    assert declare_roles("bank-a", ["bank"])["conflict_declared"] is False
    decl = declare_roles("op-a", ["log_operator", "archivist"])
    assert decl["conflict_declared"] is True
    assert decl["roles"] == ["archivist", "log_operator"]
    with pytest.raises(ValueError):
        declare_roles("bank-a", ["bank", "archivist"])
    with pytest.raises(ValueError):
        declare_roles("x", ["bank", "auditor", "supervisor"])
    with pytest.raises(ValueError):
        declare_roles("x", ["auditor", "auditor"])
    # A misspelled role must not evade bank != archivist.
    with pytest.raises(ValueError):
        declare_roles("x", ["bank", "archvist"])


def test_key_publication_and_no_resurrection():
    log = KeyTransparencyLog()
    with pytest.raises(ValueError):
        log.publish_key("key-1", "ab" * 32, ["bank"], BASE_TS)
    log.publish_key("key-1", "ab" * 32, ["auditor", "bank"], BASE_TS)
    assert log.check_key("key-1", BASE_TS - 1)[0] == "NOT_YET_PUBLISHED"
    assert log.check_key("key-1", BASE_TS + 60)[0] == "ACTIVE"
    assert log.check_key("key-1", BASE_TS + 91 * 86400)[0] == \
        "ROTATION_OVERDUE"
    assert log.check_key("nope", BASE_TS)[0] == "UNKNOWN"
    with pytest.raises(ValueError):
        log.publish_key("key-1", "cd" * 32, ["bank", "auditor"], BASE_TS)
    with pytest.raises(ValueError):
        log.revoke_key("key-1", "supervisor", "compromise", BASE_TS + 100)
    log.revoke_key("key-1", "auditor", "compromise suspected", BASE_TS + 100)
    assert log.check_key("key-1", BASE_TS + 200)[0] == "REVOKED"
    # Re-publishing the revoked key_id must not resurrect it.
    with pytest.raises(ValueError):
        log.publish_key("key-1", "ab" * 32, ["bank", "auditor"], BASE_TS + 300)
    assert log.check_key("key-1", BASE_TS + 400)[0] == "REVOKED"
    with pytest.raises(KeyError):
        log.revoke_key("nope", "bank", "x", BASE_TS)


def test_snapshot_key_status_checked_at_freshness():
    log = make_key_log()
    at = BASE_TS + 3600
    ok = {"key_id": "key-1", "key_revocation_checked_at": at - 60}
    assert snapshot_key_status(ok, log, at)[0] == "OK"
    boundary = {"key_id": "key-1",
                "key_revocation_checked_at": at - 4 * 3600}
    assert snapshot_key_status(boundary, log, at)[0] == "OK"
    for snap in (
            {"key_revocation_checked_at": at},
            {"key_id": "key-1"},
            {"key_id": "key-1",
             "key_revocation_checked_at": at - 4 * 3600 - 1},
            {"key_id": "key-1", "key_revocation_checked_at": at + 1},
            {"key_id": "key-1", "key_revocation_checked_at": True},
            {"key_id": "key-1", "key_revocation_checked_at": "recently"},
            {"key_id": "nope", "key_revocation_checked_at": at}):
        assert snapshot_key_status(snap, log, at)[0] == "INCOMPLETE", snap


def test_mirror_history_status():
    now = BASE_TS + 12 * 3600
    target = snap_hash(0)

    def receipt(kind, observed, ind_sup=True, ind_fund=True):
        return MirrorReceipt("m-1", kind, target, observed, "aa" * 64,
                             ind_sup, ind_fund)

    assert check_history_status(
        target, [receipt("public_ledger", now - 3600)], now)[0] == "VERIFIED"
    assert history_verdict(
        target, [receipt("public_ledger", now - 3600)], now) is None
    # A supervisor mirror alone never counts as independent.
    assert check_history_status(
        target, [receipt("supervisor", now - 60)], now)[0] == "UNVERIFIED"
    assert history_verdict(
        target, [receipt("supervisor", now - 60)], now) == "INCOMPLETE"
    assert check_history_status(
        target, [receipt("public_ledger", now - 60, ind_fund=False)],
        now)[0] == "UNVERIFIED"
    assert check_history_status(
        target, [receipt("public_ledger", now - 24 * 3600 - 1)],
        now)[0] == "UNVERIFIED"
    assert check_history_status(
        target, [receipt("public_ledger", now + 1)], now)[0] == "UNVERIFIED"
    assert check_history_status(target, [], now)[0] == "UNVERIFIED"
    # A misspelled kind must not count as independent.
    with pytest.raises(ValueError):
        receipt("Supervisor", now)
    with pytest.raises(ValueError):
        MirrorReceipt("m", "public_ledger", target, now, "", True, True)


def test_mirror_registry_verified_receipts():
    now = BASE_TS + 12 * 3600
    target = snap_hash(0)
    secret = bytes(range(32, 64))
    public = ed25519_publickey(secret)
    registry = MirrorKeyRegistry()
    registry.register_mirror("ledger-1", "public_ledger", public.hex(),
                             True, True, BASE_TS)
    registry.register_mirror("bcb-mirror", "supervisor", public.hex(),
                             True, True, BASE_TS)

    def signed(mid="ledger-1", kind="public_ledger", observed=now - 60,
               ind_sup=True, ind_fund=True, snap=None, key=secret):
        snap = snap or target
        sig = sign_mirror_receipt(mid, kind, snap, observed, key,
                                  ed25519_publickey(key))
        return MirrorReceipt(mid, kind, snap, observed, sig,
                             ind_sup, ind_fund)

    good = signed()
    assert verify_mirror_receipt(good, registry)[0] is True
    status, detail = check_history_status(target, [good], now,
                                          registry=registry)
    assert status == "VERIFIED" and "signature verified" in detail
    # Without a registry the legacy path still counts it, honestly.
    status, detail = check_history_status(target, [good], now)
    assert status == "VERIFIED" and "not checked" in detail

    # Forged placeholder signature: counted without registry,
    # rejected with one — the gap this round closes.
    forged = MirrorReceipt("ledger-1", "public_ledger", target, now - 60,
                           "aa" * 64, True, True)
    assert check_history_status(target, [forged], now)[0] == "VERIFIED"
    assert check_history_status(target, [forged], now,
                                registry=registry)[0] == "UNVERIFIED"
    # Wrong key, tampered hash, tampered time.
    assert not verify_mirror_receipt(
        signed(key=bytes(range(64, 96))), registry)[0]
    tampered = signed()
    tampered.snapshot_hash = snap_hash(1)
    assert not verify_mirror_receipt(tampered, registry)[0]
    late = signed()
    late.observed_at = now - 30
    assert not verify_mirror_receipt(late, registry)[0]
    # Unknown mirror, kind upgrade, independence upgrade.
    assert not verify_mirror_receipt(signed(mid="ghost"), registry)[0]
    assert not verify_mirror_receipt(
        signed(mid="bcb-mirror", kind="public_ledger"), registry)[0]
    registry.register_mirror("arch-1", "independent_archivist",
                             public.hex(), True, False, BASE_TS)
    assert not verify_mirror_receipt(
        signed(mid="arch-1", kind="independent_archivist",
               ind_fund=True), registry)[0]
    # Supervisor receipt verifies cryptographically but never counts
    # as independent, even registered with independence flags true.
    sup = signed(mid="bcb-mirror", kind="supervisor")
    assert verify_mirror_receipt(sup, registry)[0] is True
    assert check_history_status(target, [sup], now,
                                registry=registry)[0] == "UNVERIFIED"
    # Receipt dated before registration; revoked mirror (even for a
    # receipt dated before revocation); no resurrection.
    assert not verify_mirror_receipt(
        signed(observed=BASE_TS - 1), registry)[0]
    registry.revoke_mirror("ledger-1", "compromise", now)
    assert not verify_mirror_receipt(good, registry)[0]
    assert check_history_status(target, [good], now,
                                registry=registry)[0] == "UNVERIFIED"
    with pytest.raises(ValueError):
        registry.register_mirror("ledger-1", "public_ledger",
                                 public.hex(), True, True, BASE_TS)
    with pytest.raises(KeyError):
        registry.revoke_mirror("ghost", "x", now)
    # Malformed inputs fail closed, never raise.
    bad = signed(mid="bcb-mirror", kind="supervisor")
    bad.signature_hex = "zz"
    assert not verify_mirror_receipt(bad, registry)[0]
    bad.signature_hex = None
    assert not verify_mirror_receipt(bad, registry)[0]


def test_lint_requires_snapshot_hash():
    log = make_key_log()
    at = BASE_TS + 3600
    assert lint_snapshot(clean_snapshot(0, at), log, at) == []
    missing = clean_snapshot(0, at)
    del missing["snapshot_hash"]
    findings = lint_snapshot(missing, log, at)
    assert any(f["field"] == "snapshot_hash" for f in findings)
    bad = {**clean_snapshot(0, at), "snapshot_hash": "not-a-hash"}
    assert lint_snapshot(bad, log, at)
    supersede = {**clean_snapshot(0, at), "supersedes": snap_hash(9)}
    assert any(f["field"] == "correction_reason"
               for f in lint_snapshot(supersede, log, at))


def test_archivist_refusals_are_public_events_not_crashes():
    log = TransparencyLog(SEED)
    arch = Archivist("archivist-a", log, make_key_log())
    at = BASE_TS + 3600
    accepted = arch.accept_snapshot(clean_snapshot(0, at), at)
    assert accepted["accepted"] is True
    # Duplicate (also in another case) is refused and recorded.
    for ts, snap in ((at + 60, clean_snapshot(0, at + 60)),
                     (at + 120, {**clean_snapshot(0, at + 120),
                                 "snapshot_hash": snap_hash(0).upper()})):
        result = arch.accept_snapshot(snap, ts)
        assert result["accepted"] is False
        assert result["refusal"]["findings"][0]["rule"] == \
            "duplicate-snapshot"
    # Missing snapshot_hash: recorded refusal, not KeyError.
    no_hash = clean_snapshot(2, at + 180)
    del no_hash["snapshot_hash"]
    result = arch.accept_snapshot(no_hash, at + 180)
    assert result["accepted"] is False
    assert len(log.refusals) == 3
    assert len(log.entries) == 1
    # A FAIL verdict that passes lint is published, never suppressed.
    failed = arch.accept_snapshot(
        clean_snapshot(1, at + 240), at + 240,
        verify=lambda s, **kw: {"verdict": "FAIL"})
    assert failed["accepted"] is True and failed["verdict"] == "FAIL"


def test_archivist_supersession_integrity():
    log = TransparencyLog(SEED)
    arch = Archivist("archivist-a", log, make_key_log())
    at = BASE_TS + 3600
    arch.accept_snapshot(clean_snapshot(0, at), at)
    corrected = {**clean_snapshot(3, at + 60), "supersedes": snap_hash(0),
                 "correction_reason": "wrong total"}
    assert arch.accept_snapshot(corrected, at + 60)["accepted"] is True
    assert log.superseded[snap_hash(0)]["superseded_by"] == snap_hash(3)
    again = {**clean_snapshot(4, at + 120), "supersedes": snap_hash(0),
             "correction_reason": "again"}
    assert arch.accept_snapshot(again, at + 120)["accepted"] is False
    ghost = {**clean_snapshot(5, at + 180), "supersedes": snap_hash(99),
             "correction_reason": "ghost"}
    assert arch.accept_snapshot(ghost, at + 180)["accepted"] is False
    assert len(log.entries) == 2


def test_archivist_inclusion_check_and_disputes():
    log = TransparencyLog(SEED)
    arch = Archivist("archivist-a", log, make_key_log())
    at = BASE_TS + 3600
    arch.accept_snapshot(clean_snapshot(0, at), at)
    proof_object = {"snapshot_hash": snap_hash(0),
                    "liabilities_merkle_root": "12" * 32,
                    "liabilities_total_committed": 920_000_000}
    ok = arch.inclusion_check("acct-00001", 12345, {}, snap_hash(0),
                              proof_object, lambda *a: True)
    assert ok["included"] is True and ok["log_index"] == 0
    missing = arch.inclusion_check("acct-00001", 12345, {}, snap_hash(42),
                                   proof_object, lambda *a: True)
    assert missing["included"] is False
    malformed = arch.inclusion_check(
        "acct-00001", 12345, {}, snap_hash(0),
        {"snapshot_hash": snap_hash(0)}, lambda *a: True)
    assert malformed["included"] is False

    dispute = arch.register_dispute(snap_hash(0), "inclusion",
                                    "claimant-7", at + 60)
    assert dispute["status"] == "Open"
    with pytest.raises(ValueError):
        arch.register_dispute(snap_hash(0), "vibes", "claimant-7", at + 60)
    arch.resolve_dispute(dispute, "Upheld", at + 120)
    assert dispute["status"] == "Upheld"
    with pytest.raises(ValueError):
        arch.resolve_dispute(dispute, "Dismissed", at + 180)
    record = arch.record_access("guarantee_fund",
                                "creditor_list_commitment",
                                snap_hash(0), at + 240)
    assert arch.access_register == [record]


# --- Archivist -> verifier wiring (round 271) ---
# The archivist must hand its key log (and the acceptance
# timestamp) to the injected verifier, or the bank signature is
# never cryptographically checked at acceptance time; and with no
# verifier injected the recorded verdict is INCOMPLETE, never PASS.

def test_archivist_passes_key_log_and_timestamp_to_verifier():
    log = TransparencyLog(SEED)
    key_log = make_key_log()
    arch = Archivist("archivist-a", log, key_log)
    at = BASE_TS + 3600
    seen = {}

    def verify(snapshot, key_log=None, at=None):
        seen["key_log"] = key_log
        seen["at"] = at
        return {"verdict": "PASS"}

    result = arch.accept_snapshot(clean_snapshot(0, at), at, verify=verify)
    assert result["accepted"] is True and result["verdict"] == "PASS"
    assert seen["key_log"] is key_log
    assert seen["at"] == at


def test_archivist_without_verifier_records_incomplete_not_pass():
    log = TransparencyLog(SEED)
    arch = Archivist("archivist-a", log, make_key_log())
    at = BASE_TS + 3600
    result = arch.accept_snapshot(clean_snapshot(0, at), at)
    assert result["accepted"] is True
    assert result["verdict"] == "INCOMPLETE"
    assert log.entries[0].verdict == "INCOMPLETE"


def test_archivist_end_to_end_real_verifier_checks_bank_signature():
    # Real verify_snapshot injected: a wrong-key bank signature
    # that passes lint is published (lint never suppresses) with
    # verdict FAILED; a correctly signed snapshot is not FAILED.
    # The archivist holds no leaves/group_roots, so bare
    # verify_snapshot caps a valid snapshot at INCOMPLETE (root not
    # recomputed); a wrapper adding leaves= records PASS.
    from test_verify import _OTHER_SECRET, _SNAP_AT, _key_log, _signed_object
    from bankproof.verify import canonical_snapshot_hash, verify_snapshot

    def archivist_for(obj):
        obj["snapshot_hash"] = canonical_snapshot_hash(obj)
        log = TransparencyLog(SEED)
        return Archivist("archivist-a", log, _key_log()), log

    forged, _balances = _signed_object(secret=_OTHER_SECRET)
    arch, log = archivist_for(forged)
    result = arch.accept_snapshot(forged, _SNAP_AT, verify=verify_snapshot)
    assert result["accepted"] is True
    assert result["verdict"] == "FAILED"
    assert log.entries[0].verdict == "FAILED"

    valid, balances = _signed_object()
    arch, log = archivist_for(valid)
    result = arch.accept_snapshot(valid, _SNAP_AT, verify=verify_snapshot)
    assert result["accepted"] is True
    # Signature verified via the archivist's key log; INCOMPLETE
    # only because no leaves were supplied for root recomputation.
    assert result["verdict"] == "INCOMPLETE"

    valid2, balances2 = _signed_object()
    arch, log = archivist_for(valid2)
    result = arch.accept_snapshot(
        valid2, _SNAP_AT,
        verify=lambda obj, *, key_log, at: verify_snapshot(
            obj, leaves=balances2, key_log=key_log, at=at))
    assert result["accepted"] is True
    assert result["verdict"] == "PASS"
    assert log.entries[0].verdict == "PASS"
