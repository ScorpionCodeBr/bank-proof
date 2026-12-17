"""Tests for the standalone verifier (src/bankproof/verify.py).

The verifier needs no tree object: proofs are checked from
(root_hex, total, leaf, proof) only. Synthetic data only.
"""
import copy
import gc
import json
from pathlib import Path

from bankproof.merkle import (
    DEFAULT_SNAPSHOT_SALT,
    MerkleSumTree,
    _group_root,
    derive_account_id,
)
from bankproof.transparency import KeyTransparencyLog, ed25519_publickey
from bankproof.verify import (
    canonical_snapshot_hash,
    sign_snapshot,
    snapshot_signing_payload,
    verify_inclusion,
    verify_snapshot,
)

EXAMPLE_PATH = Path(__file__).resolve().parents[1] / "spec" / "proof-object.example.json"


def _small_balances(n=5):
    return {f"a{i}": (i + 1) * 100 for i in range(n)}


def _grouped_balances(n=32):
    return {f"a{i:02d}": (i + 1) * 1000 for i in range(n)}


def _canon_id(ref, salt=DEFAULT_SNAPSHOT_SALT):
    return derive_account_id(ref, salt)


def _complete_proof_object(tree, balances, salt=DEFAULT_SNAPSHOT_SALT):
    """A fully populated proof object for `tree` (receipt/anchor/signature present)."""
    obj = {
        "bank": "Synthetic Bank S.A. (EXAMPLE - NOT A REAL BANK)",
        "snapshot_id": "test-snapshot-1",
        "timestamp": "2026-12-06T23:00:00-03:00",
        "currency": "USD",
        "assets_total": tree.total + 80000000,
        "liabilities_total": tree.total,
        "equity_total": 80000000,
        "cet1": 62000000,
        "tier1": 68000000,
        "total_capital": 78000000,
        "rwa": 500000000,
        "total_exposure": 1115000000,
        "hqla": 320000000,
        "net_cash_outflows_30d": 250000000,
        "available_stable_funding": 850000000,
        "required_stable_funding": 780000000,
        "liabilities_merkle_root": tree.root_hex,
        "liabilities_total_committed": tree.total,
        "liabilities_leaf_count": len(balances),
        "tree_depth": tree.tree_depth,
        "hash_function": "SHA-256",
        "encoding_version": 1,
        "key_id": "test-key-1",
        "snapshot_salt": salt.hex(),
        "k_anonymity": tree.k_anonymity,
        "privacy_floor_met": tree.privacy_floor_met,
        "coverage": {"coverage_count": 0, "coverage_value": 0},
        "previous_snapshot_hash": "00" * 32,
        "bank_signature": "ab" * 64,
        "archivist_receipt": None,  # filled below (needs the canonical hash)
        "anchor": {"method": "opentimestamps", "anchored_at": "2026-12-06T23:05:00-03:00"},
        "verdict": "PASS",
    }
    obj["archivist_receipt"] = {
        "snapshot_hash": canonical_snapshot_hash(obj),
        "observed_at": "2026-12-06T23:01:00-03:00",
    }
    obj["anchor"]["snapshot_hash"] = canonical_snapshot_hash(obj)
    return obj


# --- verify_inclusion: standalone, no tree ---

def test_standalone_verifier_needs_no_tree():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    root_hex, total = tree.root_hex, tree.total
    account, balance = "a2", balances["a2"]
    proof = tree.inclusion_proof(account)
    account_id = _canon_id(account)
    # Destroy the tree object: verification must use (root, total,
    # leaf, proof) only.
    del tree
    gc.collect()
    assert verify_inclusion(root_hex, total, account_id, balance, proof) is True


def test_standalone_verifier_from_serialised_proof():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    proof = tree.inclusion_proof("a2")
    serialised = json.loads(json.dumps({
        "group_leaf_hashes": proof[0],
        "group_sum": proof[1],
        "main_proof": [
            None if e is None else {"direction": e[0], "sibling_hash": e[1],
                                    "sibling_sum": e[2]}
            for e in proof[2]],
    }))
    del tree
    gc.collect()
    assert verify_inclusion(
        MerkleSumTree(balances).root_hex, 1500, _canon_id("a2"), 300,
        serialised) is True


def test_standalone_verifier_grouped_mode():
    balances = _grouped_balances(32)
    tree = MerkleSumTree(balances)
    for account, balance in tree.leaves:
        proof = tree.inclusion_proof(account)
        assert verify_inclusion(tree.root_hex, tree.total, _canon_id(account),
                                balance, proof, leaf_count=len(balances)) is True


def test_standalone_verifier_rejects_tampered_direction():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    proof = tree.inclusion_proof("a2")
    assert proof is not None
    group_hashes, group_sum, main_proof = proof
    flipped = []
    for e in main_proof:
        if e is None:
            flipped.append(None)
        else:
            flipped.append(("L" if e[0] == "R" else "R", e[1], e[2]))
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), 300,
                            (group_hashes, group_sum, flipped)) is False


def test_standalone_verifier_rejects_tampered_values():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    proof = tree.inclusion_proof("a2")
    # Wrong balance, wrong root, wrong total.
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), 301,
                            proof) is False
    assert verify_inclusion("00" * 32, tree.total, _canon_id("a2"), 300,
                            proof) is False
    assert verify_inclusion(tree.root_hex, tree.total + 1, _canon_id("a2"),
                            300, proof) is False
    # Unknown account id (leaf hash not in the tree).
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("zzz"), 300,
                            proof) is False


def test_standalone_verifier_rejects_tampered_group():
    balances = _grouped_balances(32)
    tree = MerkleSumTree(balances)
    proof = tree.inclusion_proof("a00")
    assert proof is not None
    group_hashes, group_sum, main_proof = proof
    # A leaf hash in the group replaced: group commitment no longer matches.
    tampered_hashes = list(group_hashes)
    tampered_hashes[0] = "ff" * 32
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a00"),
                            balances["a00"],
                            (tampered_hashes, group_sum, main_proof)) is False
    # Group sum altered: same failure.
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a00"),
                            balances["a00"],
                            (group_hashes, group_sum + 1, main_proof)) is False


def test_standalone_verifier_rejects_overlong_proof():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    proof = tree.inclusion_proof("a2")
    assert proof is not None
    group_hashes, group_sum, main_proof = proof
    overlong = list(main_proof) + [("R", "00" * 32, 0)]
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), 300,
                            (group_hashes, group_sum, overlong),
                            leaf_count=5) is False
    # The same overlong proof without a leaf_count bound still fails
    # on the root, because the extra level changes the recomputation.
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), 300,
                            (group_hashes, group_sum, overlong)) is False


def test_standalone_verifier_rejects_malformed_input():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    proof = tree.inclusion_proof("a2")
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), 300,
                            None) is False
    assert verify_inclusion(tree.root_hex, tree.total, b"short", 300,
                            proof) is False
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), -1,
                            proof) is False
    assert verify_inclusion("not-hex", tree.total, _canon_id("a2"), 300,
                            proof) is False
    assert verify_inclusion(tree.root_hex, tree.total, _canon_id("a2"), 300,
                            ("bad", "shape")) is False


# --- verify_snapshot ---

def test_verify_snapshot_structure_passes_but_no_key_log_is_incomplete():
    balances = _grouped_balances(32)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "INCOMPLETE", result  # signature unchecked
    assert result["failures"] == []
    assert result["checks"]["root_recomputation"]["status"] == "pass"


def test_verify_snapshot_group_roots_recompute_but_no_key_log():
    balances = _grouped_balances(32)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    group_roots = []
    for group in tree._group_list:
        leaf_hashes = [h for _, _, _, h in group]
        group_sum = sum(b for _, _, b, _ in group)
        group_roots.append((_group_root(leaf_hashes, group_sum).hex(), group_sum))
    result = verify_snapshot(obj, group_roots=group_roots)
    assert result["verdict"] == "INCOMPLETE", result  # signature unchecked
    assert result["failures"] == []
    assert result["checks"]["root_recomputation"]["status"] == "pass"


def test_verify_snapshot_fails_on_totals_mismatch():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    obj["liabilities_total_committed"] += 1
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["totals"]["status"] == "fail"


def test_verify_snapshot_fails_on_wrong_root():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    obj["liabilities_merkle_root"] = "00" * 32
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["root_recomputation"]["status"] == "fail"


def test_verify_snapshot_incomplete_without_leaves():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    result = verify_snapshot(obj)
    assert result["verdict"] == "INCOMPLETE"
    assert result["checks"]["root_recomputation"]["status"] == "skipped"


def test_verify_snapshot_incomplete_without_receipt_anchor_signature():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    obj["bank_signature"] = None
    obj["archivist_receipt"] = None
    obj["anchor"] = None
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "INCOMPLETE"
    assert result["checks"]["bank_signature"]["status"] == "incomplete"
    assert result["checks"]["archivist_receipt"]["status"] == "incomplete"
    assert result["checks"]["anchor"]["status"] == "incomplete"


def test_verify_snapshot_incomplete_on_missing_field():
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    del obj["coverage"]  # required field outside the canonical hash
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "INCOMPLETE"
    assert result["checks"]["schema"]["status"] == "incomplete"


def test_verify_snapshot_receipt_binds_committed_fields():
    # Deleting a committed field changes the canonical snapshot hash,
    # so the archivist receipt no longer matches: FAILED, not INCOMPLETE.
    balances = _small_balances(5)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    del obj["key_id"]
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["archivist_receipt"]["status"] == "fail"


def test_verify_snapshot_sub_floor_flag_is_honest():
    balances = _small_balances(3)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    result = verify_snapshot(obj, leaves=balances)
    # No key log: signature unchecked, so INCOMPLETE, never PASS.
    assert result["verdict"] == "INCOMPLETE", result
    assert result["failures"] == []
    assert result["checks"]["privacy_floor"]["status"] == "pass"
    # Lying about the floor is a failure, not an incompleteness.
    lying = copy.deepcopy(obj)
    lying["privacy_floor_met"] = True
    lying["k_anonymity"] = 16
    assert verify_snapshot(lying, leaves=balances)["verdict"] == "FAILED"


def test_verify_snapshot_example_file():
    obj = json.loads(EXAMPLE_PATH.read_text())
    assert obj["liabilities_merkle_root"] != "see output of python -m bankproof.demo"
    assert obj["encoding_version"] == 1
    assert obj["hash_function"] == "SHA-256"
    assert obj["tree_depth"] == 10
    # No leaves supplied and no receipt/anchor/signature: honestly INCOMPLETE.
    result = verify_snapshot(obj)
    assert result["verdict"] == "INCOMPLETE"
    assert result["checks"]["schema"]["status"] == "pass"
    assert result["checks"]["root_recomputation"]["status"] == "skipped"
    # The embedded example inclusion proof verifies standalone.
    proof = obj["example_inclusion_proof"]
    assert verify_inclusion(obj["liabilities_merkle_root"],
                            obj["liabilities_total_committed"],
                            bytes.fromhex(proof["account_id"]),
                            proof["balance"], proof,
                            leaf_count=obj["liabilities_leaf_count"]) is True


# --- verify_snapshot with key log: Ed25519 bank signature (round 268) ---
# Synthetic test-only keys (deterministic seeds, labelled as such).
_TEST_SECRET = bytes.fromhex("11" * 32)   # TEST ONLY, never a real key
_OTHER_SECRET = bytes.fromhex("22" * 32)  # TEST ONLY
_SNAP_AT = 1765000000  # evaluation epoch for the signed-object helper


def _signed_object(secret=_TEST_SECRET, key_id="test-key-1"):
    balances = _grouped_balances(32)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)
    obj["key_id"] = key_id
    obj["key_revocation_checked_at"] = _SNAP_AT - 60
    # key_id is in the canonical hash: rebind receipt, then sign.
    obj["archivist_receipt"]["snapshot_hash"] = canonical_snapshot_hash(obj)
    obj["bank_signature"] = sign_snapshot(obj, secret)
    return obj, balances


def _key_log(secret=_TEST_SECRET, key_id="test-key-1",
             published_at=_SNAP_AT - 86400, revoked=False):
    log = KeyTransparencyLog()
    log.publish_key(key_id, ed25519_publickey(secret).hex(),
                    ["bank", "auditor"], published_at)
    if revoked:
        log.revoke_key(key_id, "auditor", "compromise suspected (test)",
                       _SNAP_AT - 3600)
    return log


def test_verify_snapshot_valid_signature_with_key_log_passes():
    obj, balances = _signed_object()
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "PASS", result
    assert result["checks"]["bank_signature"]["status"] == "pass"
    assert "cryptographically verified" in \
        result["checks"]["bank_signature"]["detail"]
    assert result["checks"]["key_revocation"]["status"] == "pass"
    assert any("trusted as presented" in x for x in result["limitations"])


def test_verify_snapshot_forged_signature_fails():
    obj, balances = _signed_object()
    obj["bank_signature"] = "cd" * 64  # well-formed, not a real signature
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["bank_signature"]["status"] == "fail"


def test_verify_snapshot_wrong_key_signature_fails():
    # Signed by a different key than the one published for key_id.
    obj, balances = _signed_object(secret=_OTHER_SECRET)
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["bank_signature"]["status"] == "fail"


def test_verify_snapshot_tampered_after_signing_fails():
    obj, balances = _signed_object()
    obj["assets_total"] += 1  # committed field: canonical hash changes
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["bank_signature"]["status"] == "fail"


def test_verify_snapshot_unknown_key_fails():
    obj, balances = _signed_object(key_id="never-published")
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["bank_signature"]["status"] == "fail"
    assert result["checks"]["key_revocation"]["status"] == "fail"


def test_verify_snapshot_revoked_key_fails():
    obj, balances = _signed_object()
    result = verify_snapshot(obj, leaves=balances,
                             key_log=_key_log(revoked=True), at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["key_revocation"]["status"] == "fail"
    # The signature itself is cryptographically valid; the key axis fails.
    assert result["checks"]["bank_signature"]["status"] == "pass"


def test_verify_snapshot_key_published_after_snapshot_fails():
    obj, balances = _signed_object()
    log = _key_log(published_at=_SNAP_AT + 3600)
    result = verify_snapshot(obj, leaves=balances, key_log=log, at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["key_revocation"]["status"] == "fail"


def test_verify_snapshot_stale_or_missing_revocation_check_fails():
    obj, balances = _signed_object()
    obj["key_revocation_checked_at"] = _SNAP_AT - 5 * 3600  # > 4h bound
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    assert result["checks"]["key_revocation"]["status"] == "fail"
    obj2, _ = _signed_object()
    del obj2["key_revocation_checked_at"]
    result2 = verify_snapshot(obj2, leaves=balances, key_log=_key_log(),
                              at=_SNAP_AT)
    assert result2["verdict"] == "FAILED"
    assert result2["checks"]["key_revocation"]["status"] == "fail"


def test_verify_snapshot_malformed_key_inputs_fail_closed():
    obj, balances = _signed_object()
    for bad_at in (True, "now", -1, 1.5):
        result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                                 at=bad_at)
        assert result["verdict"] == "FAILED", bad_at
    obj["key_revocation_checked_at"] = True  # bool is not a timestamp
    result = verify_snapshot(obj, leaves=balances, key_log=_key_log(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"
    # A malformed key log object must fail closed, never raise.
    result = verify_snapshot(obj, leaves=balances, key_log=object(),
                             at=_SNAP_AT)
    assert result["verdict"] == "FAILED"


def test_verify_snapshot_no_key_log_unchanged_but_honest():
    # 2026-12-17 correction: a placeholder signature with no key log
    # can no longer reach PASS; the check cannot be performed.
    balances = _grouped_balances(32)
    tree = MerkleSumTree(balances)
    obj = _complete_proof_object(tree, balances)  # placeholder signature
    result = verify_snapshot(obj, leaves=balances)
    assert result["verdict"] == "INCOMPLETE", result
    assert result["checks"]["bank_signature"]["status"] == "incomplete"
    assert "no key log was supplied" in \
        result["checks"]["bank_signature"]["detail"]
    assert result["checks"]["key_revocation"]["status"] == "not_checked"
    assert "no key log supplied" in \
        result["checks"]["key_revocation"]["detail"]
    joined = " ".join(result["limitations"])
    assert "does not exist yet" not in joined
    assert "no key log was supplied" in joined


def test_snapshot_signing_payload_is_domain_separated():
    obj, _ = _signed_object()
    payload = snapshot_signing_payload(obj)
    assert payload == b"bankproof-snapshot-v1:" + bytes.fromhex(
        canonical_snapshot_hash(obj))
