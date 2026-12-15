"""Tests for the emulated auditor role + publish-what-broke report.

Synthetic data only; auditor/SPI/M1 are emulated in-process.
"""
import copy
import json

from bankproof import auditor as aud
from bankproof import pilot


def _bundle(**kw):
    return pilot.run_and_export(**kw)


def test_clean_days_co_signed_break_and_gap_flagged():
    att = aud.audit_bundle(_bundle())
    assert att["summary"]["DISPUTED"] == 0
    assert att["summary"]["CO_SIGNED"] > 0
    assert att["summary"]["CO_SIGNED_WITH_FINDINGS"] >= 2
    codes = {f["code"] for d in att["days"] for f in d["findings"]}
    assert "RECONCILIATION_BREAK" in codes
    assert "SUSPENSE_RESOLVED" in codes
    assert "PUBLICATION_GAP" in codes
    assert aud.verify_attestation(att, _bundle())["verdict"] == "PASS"
    json.dumps(att)  # attestation is a publishable JSON artefact


def test_hiding_the_break_is_disputed():
    bundle = _bundle()
    tampered = copy.deepcopy(bundle)
    for pub in tampered["publications"]:
        rec = pub["object"]["reconciliation"]
        if rec["unreconciled"]:
            rec["unreconciled"] = 0
            rec["suspense_balance"] = 0
    att = aud.audit_bundle(tampered)
    assert att["summary"]["DISPUTED"] >= 1
    disputed = [d for d in att["days"] if d["status"] == "DISPUTED"]
    codes = {f["code"] for d in disputed for f in d["findings"]}
    assert codes & {"VERIFY_FAILED", "ARITHMETIC_MISMATCH",
                    "SUSPENSE_LEAF_MISMATCH", "HASH_MISMATCH"}


def test_attestation_tamper_and_wrong_bundle_fail():
    bundle = _bundle()
    att = aud.audit_bundle(bundle)
    forged = copy.deepcopy(att)
    forged["summary"]["DISPUTED"] = 99
    assert aud.verify_attestation(forged, bundle)["verdict"] == "FAILED"
    other = _bundle(seed=7)
    assert aud.verify_attestation(att, other)["verdict"] == "FAILED"


def test_publish_what_broke_report_names_amounts_and_resolution():
    bundle = _bundle()
    report = aud.publish_what_broke_report(bundle, aud.audit_bundle(bundle))
    assert "1,234,567 minor units" in report
    assert "RECONCILIATION_BREAK" in report
    assert "SUSPENSE_RESOLVED" in report
    assert "PUBLICATION_GAP" in report
    assert "EMULATED" in report
    assert "Attestation stranger-check: **PASS**" in report


def test_nothing_broke_is_stated_explicitly():
    bundle = _bundle(break_day=0, resolve_day=0, gap_day=0)
    att = aud.audit_bundle(bundle)
    assert att["summary"] == {"CO_SIGNED": len(att["days"]),
                              "CO_SIGNED_WITH_FINDINGS": 0, "DISPUTED": 0}
    report = aud.publish_what_broke_report(bundle, att)
    assert "Nothing broke in this period" in report


def test_auditor_key_distinct_and_format_constants_match_pilot():
    assert aud.SUSPENSE_LEAF == pilot.SUSPENSE_LEAF
    entry = aud.auditor_key_entry(1_700_000_000)
    assert entry["public_key"] != _bundle()["key_log_entry"]["public_key"]
    assert entry["published_by"] == ["auditor", "bank"]
