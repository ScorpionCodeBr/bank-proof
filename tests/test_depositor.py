"""Depositor inclusion-proof flow + dispute path (round 277)."""
import copy

import pytest

from bankproof.auditor import audit_bundle
from bankproof.depositor import (adjudicate_dispute, file_dispute,
                                 issue_receipt, verify_receipt,
                                 volunteer_run)
from bankproof.pilot import run_and_export


@pytest.fixture(scope="module")
def bundle():
    return run_and_export()


@pytest.fixture(scope="module")
def attestation(bundle):
    return audit_bundle(bundle)


def _latest(bundle):
    return bundle["publications"][-1]["object"]["snapshot_id"]


def test_receipt_verifies_standalone_and_bound(bundle, attestation):
    sid = _latest(bundle)
    receipt = issue_receipt(bundle, sid, "acct-00042")
    assert verify_receipt(receipt)["verdict"] == "VERIFIED"
    bound = verify_receipt(receipt, bundle=bundle,
                           attestation=attestation,
                           expected_balance=receipt["balance_minor"])
    assert bound == {"verdict": "VERIFIED", "failures": []}


def test_tampered_balance_or_proof_fails(bundle):
    receipt = issue_receipt(bundle, _latest(bundle), "acct-00042")
    bad = copy.deepcopy(receipt)
    bad["balance_minor"] += 1
    assert verify_receipt(bad)["verdict"] == "FAILED"
    bad2 = copy.deepcopy(receipt)
    bad2["proof"]["group_sum"] += 1
    assert verify_receipt(bad2)["verdict"] == "FAILED"


def test_expected_balance_mismatch_is_named(bundle):
    receipt = issue_receipt(bundle, _latest(bundle), "acct-00042")
    out = verify_receipt(
        receipt, expected_balance=receipt["balance_minor"] + 100)
    assert out["verdict"] == "FAILED"
    assert "expected" in out["failures"][0]


def test_issue_refuses_missing_account_or_snapshot(bundle):
    with pytest.raises(KeyError):
        issue_receipt(bundle, _latest(bundle), "acct-99999")
    with pytest.raises(KeyError):
        issue_receipt(bundle, "pilot-1999-01-01", "acct-00042")


def test_dispute_outcomes(bundle):
    sid = _latest(bundle)
    receipt = issue_receipt(bundle, sid, "acct-00042")
    wrong = file_dispute(account_ref="acct-00042", snapshot_id=sid,
                         claimed_balance=receipt["balance_minor"] + 100,
                         receipt=receipt)
    assert "acct-00042" not in str(wrong)  # public record is hashed
    assert adjudicate_dispute(wrong, bundle,
                              account_ref="acct-00042")["outcome"] \
        == "UPHELD_BALANCE_DISCREPANCY"
    right = file_dispute(account_ref="acct-00042", snapshot_id=sid,
                         claimed_balance=receipt["balance_minor"])
    assert adjudicate_dispute(right, bundle,
                              account_ref="acct-00042")["outcome"] \
        == "REJECTED_BALANCE_MATCHES"
    missing = file_dispute(account_ref="acct-99999", snapshot_id=sid,
                           claimed_balance=50_000)
    assert adjudicate_dispute(missing, bundle,
                              account_ref="acct-99999")["outcome"] \
        == "UPHELD_ACCOUNT_NOT_IN_TREE"
    assert adjudicate_dispute(missing, bundle,
                              account_ref="acct-00042")["outcome"] \
        == "REJECTED_REFERENCE_MISMATCH"


def test_volunteer_run_all_verified(bundle, attestation):
    refs = [f"acct-{i:05d}" for i in range(25)]
    run = volunteer_run(bundle, attestation, refs)
    assert run["verified"] == run["volunteers"] == 25
    assert run["failed"] == []
