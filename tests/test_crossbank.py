"""Cross-bank comparison dashboard form (round 280)."""
import copy

import pytest

from bankproof.auditor import audit_bundle
from bankproof.crossbank import (COMPARISON_FORMAT,
                                 build_cross_bank_comparison,
                                 emulated_fixture,
                                 render_cross_bank_comparison)


@pytest.fixture(scope="module")
def entries():
    return emulated_fixture()


@pytest.fixture(scope="module")
def comparison(entries):
    return build_cross_bank_comparison(entries)


def _inst(comparison, institution_id):
    return next(i for i in comparison["institutions"]
                if i["institution_id"] == institution_id)


def test_shape_same_rows_for_every_institution(comparison, entries):
    assert comparison["format"] == COMPARISON_FORMAT
    assert comparison["emulated"]
    assert [i["institution_id"] for i in comparison["institutions"]] == \
        ["emulated-a", "emulated-b", "emulated-c"]
    row_ids = [r["id"] for r in comparison["rows"]]
    assert "KM1-5" in row_ids and "BP-4" in row_ids
    for inst in comparison["institutions"]:
        assert set(inst["series"]) == set(row_ids)
        assert set(inst["latest"]) == set(row_ids)
        assert len(inst["coverage"]) == len(comparison["dates"])
    # Latest values are the institutions' own published values,
    # recomputed — never invented.
    latest_b = entries[1]["bundle"]["publications"][-1]["object"]
    assert _inst(comparison, "emulated-b")["latest"]["KM1-1"] == \
        latest_b["cet1"]
    assert _inst(comparison, "emulated-b")["latest"]["KM1-5"] == \
        latest_b["cet1"] * 10000 // latest_b["rwa"]


def test_alignment_gap_cells_are_explicit_never_interpolated(comparison):
    c = _inst(comparison, "emulated-c")
    states = {cell["date"]: cell["state"] for cell in c["coverage"]}
    # C starts two days after A/B and skips one day mid-period.
    assert states[comparison["dates"][0]] == "BEFORE_FIRST_PUBLICATION"
    assert "MISSING_PUBLICATION" in states.values()
    for row_id, series in c["series"].items():
        for cell in series:
            if cell["state"] != "PUBLISHED":
                assert cell["value"] is None, (row_id, cell)
    # The gap cell sits between published neighbours whose values
    # exist — proof nothing was carried forward into it.
    series = c["series"]["BP-1"]
    gap = next(i for i, cell in enumerate(series)
               if cell["state"] == "MISSING_PUBLICATION")
    assert series[gap - 1]["value"] is not None
    assert series[gap + 1]["value"] is not None
    assert "MISSING (no publication)" in \
        render_cross_bank_comparison(comparison)


def test_exceptions_surface_per_bank_not_averaged(comparison):
    a, b, c = (_inst(comparison, i)
               for i in ("emulated-a", "emulated-b", "emulated-c"))
    assert a["exceptions"] == []  # clean institution stays clean
    b_codes = {e["code"] for e in b["exceptions"]}
    assert {"RECONCILIATION_BREAK", "SUSPENSE_OPEN",
            "MINIMUM_FLAG"} <= b_codes  # CET1 4.00% < 4.50% minimum
    assert "PUBLICATION_GAP" in {e["code"] for e in c["exceptions"]}
    assert b["exception_counts"]["SUSPENSE_OPEN"] >= 1
    text = render_cross_bank_comparison(comparison)
    assert "No exceptions in this period" in text  # stated for A


def test_no_ranking_no_composite_score(comparison):
    assert comparison["ranking"] is None
    assert comparison["composite_score"] is None
    text = render_cross_bank_comparison(comparison)
    assert "No ranking and no composite score" in text
    assert "FICTIONAL - NOT A REAL BANK" in text
    assert "NOT a supervisor filing" in text


def test_duplicate_and_single_institution_rejected(entries):
    with pytest.raises(ValueError):
        build_cross_bank_comparison(entries[:1])
    dup = [entries[0], dict(entries[1],
                            institution_id=entries[0]["institution_id"])]
    with pytest.raises(ValueError):
        build_cross_bank_comparison(dup)
    same_bundle = [entries[0],
                   {"institution_id": "emulated-x",
                    "bundle": entries[0]["bundle"], "attestation": None}]
    with pytest.raises(ValueError):
        build_cross_bank_comparison(same_bundle)


def test_unbound_attestation_fails_closed(entries):
    bad = copy.deepcopy(entries[:2])
    bad[1]["attestation"] = audit_bundle(entries[0]["bundle"])
    with pytest.raises(ValueError):
        build_cross_bank_comparison(bad)
    wrong = [{"institution_id": "x", "bundle": {"format": "nope",
                                                "publications": []},
              "attestation": None}, entries[0]]
    with pytest.raises(ValueError):
        build_cross_bank_comparison(wrong)


def test_render_is_deterministic(comparison):
    text = render_cross_bank_comparison(comparison)
    assert text == render_cross_bank_comparison(comparison)
    assert text == render_cross_bank_comparison(
        build_cross_bank_comparison(emulated_fixture()))
