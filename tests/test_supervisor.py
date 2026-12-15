"""Supervisor continuous Pillar 3 report form (round 279)."""
import copy

import pytest

from bankproof.auditor import audit_bundle
from bankproof.pilot import run_and_export
from bankproof.supervisor import (REPORT_FORMAT, build_supervisor_report,
                                  render_supervisor_report)


@pytest.fixture(scope="module")
def bundle():
    return run_and_export()


def test_report_shape_and_km1_window(bundle):
    report = build_supervisor_report(bundle, audit_bundle(bundle))
    assert report["format"] == REPORT_FORMAT and report["emulated"]
    assert len(report["columns"]) == 5  # T-4..T publications
    assert report["columns"][-1]["snapshot_hash"] == \
        bundle["publications"][-1]["snapshot_hash"]
    rows = {r["id"]: r for r in report["rows"]}
    latest = bundle["publications"][-1]["object"]
    assert rows["KM1-1"]["values"][-1] == latest["cet1"]
    assert rows["KM1-5"]["values"][-1] == \
        latest["cet1"] * 10000 // latest["rwa"]
    assert rows["BP-4"]["values"][-1] == \
        latest["reconciliation"]["demand_deposits_total"]
    assert {n["template"] for n in report["not_published"]} >= \
        {"CC1/CC2", "OV1", "Pillar 2"}


def test_exceptions_surface_break_gap_and_suspense(bundle):
    codes = [e["code"] for e in
             build_supervisor_report(bundle)["exceptions"]]
    assert "RECONCILIATION_BREAK" in codes
    assert "PUBLICATION_GAP" in codes
    assert "SUSPENSE_OPEN" in codes
    assert "LINKAGE_FAILED" not in codes


def test_clean_period_states_no_exceptions():
    clean = run_and_export(days=3, break_day=0, resolve_day=0, gap_day=0)
    report = build_supervisor_report(clean)
    assert report["exceptions"] == []
    assert "No exceptions" in render_supervisor_report(report)


def test_tampered_linkage_and_minimum_are_flagged(bundle):
    bad = copy.deepcopy(bundle)
    bad["publications"][-1]["object"]["assets_total"] += 1
    bad["publications"][-1]["object"]["cet1"] = 1  # ratio collapses
    codes = [e["code"] for e in build_supervisor_report(bad)["exceptions"]]
    assert "LINKAGE_FAILED" in codes and "MINIMUM_FLAG" in codes


def test_unbound_attestation_and_wrong_format_fail_closed(bundle):
    att = audit_bundle(bundle)
    other = run_and_export(seed=7)
    with pytest.raises(ValueError):
        build_supervisor_report(other, att)
    with pytest.raises(ValueError):
        build_supervisor_report({"format": "nope", "publications": []})
    with pytest.raises(ValueError):
        build_supervisor_report({"format": "bankproof-pilot-bundle-v1",
                                 "publications": []})


def test_render_is_deterministic_and_labelled(bundle):
    report = build_supervisor_report(bundle, audit_bundle(bundle))
    text = render_supervisor_report(report)
    assert text == render_supervisor_report(report)
    assert "NOT a filing" in text and "KM1-5" in text
    assert "never invented" in text
