"""Regressions for the 2026-12-17 total-correction adversarial pass.

Every case here verified PASS/True before the fix.
"""
import copy
import hashlib

from bankproof.merkle import (DEFAULT_SNAPSHOT_SALT, MerkleSumTree,
                              _group_root, _leaf_hash, derive_account_id)
from bankproof.transparency import ed25519_verify
from bankproof.verify import (canonical_snapshot_hash, verify_inclusion,
                              verify_snapshot)
from tests.test_verify import _complete_proof_object, _grouped_balances


def _fabricated_group(group_sum, n=16, dup=False):
    aid = derive_account_id("victim", DEFAULT_SNAPSHOT_SALT)
    h = _leaf_hash(aid, 100000)
    hashes = [h] * n if dup else [h] + [
        hashlib.sha256(f"fake{i}".encode()).digest() for i in range(n - 1)]
    return aid, _group_root(hashes, group_sum).hex(), [x.hex() for x in hashes]


def test_group_sum_below_own_balance_rejected():
    aid, root, hashes = _fabricated_group(10)
    assert verify_inclusion(root, 10, aid, 100000, (hashes, 10, [])) is False


def test_oversized_and_duplicate_groups_rejected():
    aid, root, hashes = _fabricated_group(100000, n=500, dup=True)
    assert verify_inclusion(root, 100000, aid, 100000,
                            (hashes, 100000, [])) is False
    aid, root, hashes = _fabricated_group(100000, n=16, dup=True)
    assert verify_inclusion(root, 100000, aid, 100000,
                            (hashes, 100000, [])) is False


def _obj(n=16):
    b = _grouped_balances(n); t = MerkleSumTree(b)
    return b, t, _complete_proof_object(t, b)


def test_leaf_count_must_match_leaf_list():
    b, t, o = _obj(); o["liabilities_leaf_count"] = 17
    o["archivist_receipt"]["snapshot_hash"] = canonical_snapshot_hash(o)
    o["anchor"]["snapshot_hash"] = canonical_snapshot_hash(o)
    assert verify_snapshot(o, leaves=b)["verdict"] == "FAILED"


def test_one_group_root_cannot_stand_for_a_million_leaves():
    b, t, o = _obj(); o["liabilities_leaf_count"] = 1000000
    o["archivist_receipt"]["snapshot_hash"] = canonical_snapshot_hash(o)
    o["anchor"]["snapshot_hash"] = canonical_snapshot_hash(o)
    assert verify_snapshot(o, group_roots=[(t.root_hex, t.total)])["verdict"] == "FAILED"


def test_group_root_types_are_strict():
    b, t, o = _obj()
    assert verify_snapshot(o, group_roots=[
        {"hash": t.root_hex, "sum": str(t.total)}])["verdict"] == "FAILED"


def test_unbound_or_replayed_anchor_never_passes():
    b, t, o = _obj()
    o["anchor"] = {"method": "anything", "anchored_at": "1999-01-01"}
    r = verify_snapshot(o, leaves=b)
    assert r["checks"]["anchor"]["status"] == "incomplete"
    o["anchor"]["snapshot_hash"] = "00" * 32
    assert verify_snapshot(o, leaves=b)["verdict"] == "FAILED"


def test_zero_signature_without_key_log_is_incomplete():
    b, t, o = _obj(); o["bank_signature"] = "00" * 64
    assert verify_snapshot(o, leaves=b)["verdict"] == "INCOMPLETE"


def test_coverage_cannot_exceed_commitment():
    b, t, o = _obj()
    o["coverage"] = {"coverage_count": 999999, "coverage_value": 10**15}
    assert verify_snapshot(o, leaves=b)["verdict"] == "FAILED"


def test_identity_public_key_signature_rejected():
    # Identity A (y=1): R=[1]B, S=1 would satisfy the bare equation.
    from bankproof.transparency import _B, _encodepoint
    sig = _encodepoint(_B) + (1).to_bytes(32, "little")
    identity = (1).to_bytes(32, "little")
    assert ed25519_verify(sig, b"any message", identity) is False
