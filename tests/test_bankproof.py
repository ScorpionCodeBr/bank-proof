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


def test_negative_liability_rejected():
    with pytest.raises(ValueError):
        MerkleSumTree({"a1": -5})
