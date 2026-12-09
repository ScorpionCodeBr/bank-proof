"""Tests for the BankProof v0.1 prototype (synthetic data only)."""
import pytest
from bankproof.ratios import Snapshot, check_snapshot, verdict
from bankproof.merkle import MerkleSumTree


def _good() -> Snapshot:
    return Snapshot(assets_total=1_000, liabilities_total=920, equity_total=80,
                    cet1=62, tier1=68, total_capital=78, rwa=500,
                    total_exposure=1_115, hqla=320, net_cash_outflows_30d=250,
                    available_stable_funding=850, required_stable_funding=780)


def test_good_snapshot_passes():
    assert verdict(check_snapshot(_good())) == "PASS"


def test_identity_failure_is_caught():
    bad = Snapshot(**{**_good().__dict__, "assets_total": 999})
    assert verdict(check_snapshot(bad)) == "FAIL"


def test_low_cet1_is_caught():
    bad = Snapshot(**{**_good().__dict__, "cet1": 10})
    assert verdict(check_snapshot(bad)) == "FAIL"


def test_low_lcr_is_caught():
    bad = Snapshot(**{**_good().__dict__, "hqla": 100})
    assert verdict(check_snapshot(bad)) == "FAIL"


def test_merkle_total_and_inclusion():
    tree = MerkleSumTree({"a1": 100, "a2": 200, "a3": 300})
    assert tree.total == 600
    assert tree.inclusion_proof("a2") is not None
    assert tree.inclusion_proof("missing") is None


def test_merkle_proof_verifies_hash_and_sum():
    tree = MerkleSumTree({"a1": 100, "a2": 200, "a3": 300, "a4": 400, "a5": 50})
    for account, balance in tree.leaves:
        proof = tree.inclusion_proof(account)
        assert proof is not None
        assert tree.verify_inclusion(account, balance, proof) is True
        # the sibling sums along the path plus the leaf balance are the total
        assert balance + sum(e[1] for e in proof if e is not None) == tree.total


def test_merkle_tampered_balance_fails_verification():
    tree = MerkleSumTree({"a1": 100, "a2": 200, "a3": 300})
    proof = tree.inclusion_proof("a2")
    assert tree.verify_inclusion("a2", 201, proof) is False


def test_merkle_tampered_sibling_sum_fails_verification():
    tree = MerkleSumTree({"a1": 100, "a2": 200, "a3": 300})
    proof = tree.inclusion_proof("a2")
    assert proof is not None
    tampered = [None if e is None else (e[0], e[1] + 1) for e in proof]
    assert tree.verify_inclusion("a2", 200, tampered) is False


def test_merkle_total_is_bound_to_root():
    # Same leaf set, one balance changed: different root, old proof fails.
    tree = MerkleSumTree({"a1": 100, "a2": 200, "a3": 300})
    other = MerkleSumTree({"a1": 100, "a2": 200, "a3": 301})
    assert other.root != tree.root
    assert other.total == 601
    assert other.verify_inclusion("a2", 200, tree.inclusion_proof("a2")) is False


def test_negative_liability_rejected():
    with pytest.raises(ValueError):
        MerkleSumTree({"a1": -5})
