"""Daily verifiable M1 proxy form (round 281)."""
import copy

import pytest

from bankproof.auditor import audit_bundle
from bankproof.m1proxy import (PROXY_FORMAT, build_m1_proxy,
                               emulated_fixture, render_m1_proxy)


@pytest.fixture(scope="module")
def fixture():
    return emulated_fixture()


@pytest.fixture(scope="module")
def proxy(fixture):
    entries, reference, label = fixture
    return build_m1_proxy(entries, reference_monthly=reference,
                          reference_label=label)


def _deposits(entry, date):
    for pub in entry["bundle"]["publications"]:
        obj = pub["object"]
        if obj["timestamp"][:10] == date:
            return obj["reconciliation"]["demand_deposits_total"]
    return None


def test_full_coverage_sum_is_exact(proxy, fixture):
    entries, _ref, _label = fixture
    assert proxy["format"] == PROXY_FORMAT
    assert proxy["emulated"] and proxy["is_bcb_m1"] is False
    full = [r for r in proxy["rows"] if r["coverage_state"] == "FULL"]
    assert full, "fixture must exercise full coverage"
    for row in full:
        expected = sum(_deposits(e, row["date"]) for e in entries)
        assert row["proxy_minor"] == expected
        assert row["is_partial"] is False
        assert row["missing"] == []
        assert set(row["included"]) == set(proxy["participants"])


def test_partial_coverage_labelled_missing_listed_no_carry_forward(
        proxy, fixture):
    entries, _ref, _label = fixture
    partial = [r for r in proxy["rows"] if r["is_partial"]]
    assert partial, "fixture must exercise partial coverage"
    for row in partial:
        assert row["coverage_state"] == "PARTIAL"
        assert "not a system total" in row["proxy_label"]
        missing_ids = {m["institution_id"] for m in row["missing"]}
        assert missing_ids == set(proxy["participants"]) \
            - set(row["included"])
        for mid in missing_ids:
            assert row["contributions"][mid] is None
        # Sum is exactly the included institutions — nothing carried
        # forward from a missing institution's neighbouring days.
        assert row["proxy_minor"] == sum(
            _deposits(e, row["date"]) for e in entries
            if e["institution_id"] in row["included"])
    # C starts late: first dates miss it as BEFORE_FIRST_PUBLICATION.
    first = proxy["rows"][0]
    assert first["missing"] == [{
        "institution_id": "emulated-c",
        "state": "BEFORE_FIRST_PUBLICATION"}]
    states = {m["state"] for r in proxy["rows"] for m in r["missing"]}
    assert "MISSING_PUBLICATION" in states
    assert "AFTER_LAST_PUBLICATION" in states
    text = render_m1_proxy(proxy)
    assert "PARTIAL" in text and "never a system total" in text
    assert "NOT BCB M1" in text


def test_flow_only_where_coverage_comparable(proxy):
    rows = proxy["rows"]
    assert rows[0]["flow"]["state"] == "NO_PREVIOUS_DATE"
    assert rows[0]["flow"]["change_minor"] is None
    comparable = [r for r in rows
                  if r["flow"]["state"] == "COMPARABLE"]
    not_comparable = [r for r in rows
                      if r["flow"]["state"] == "NOT_COMPARABLE"]
    assert comparable and not_comparable
    for prev, row in zip(rows, rows[1:]):
        if set(row["included"]) == set(prev["included"]):
            assert row["flow"]["state"] == "COMPARABLE"
            assert row["flow"]["change_minor"] == \
                row["proxy_minor"] - prev["proxy_minor"]
            assert row["flow"]["change_bps"] == \
                row["flow"]["change_minor"] * 10000 \
                // prev["proxy_minor"]
            assert row["flow"]["previous_date"] == prev["date"]
            assert row["flow"]["interval_days"] >= 1
        else:
            assert row["flow"]["state"] == "NOT_COMPARABLE"
            assert row["flow"]["change_minor"] is None
            assert row["flow"]["change_bps"] is None
    assert "NOT COMPARABLE" in render_m1_proxy(proxy)


def test_reference_coverage_ratio_only_when_supplied(proxy, fixture):
    entries, reference, _label = fixture
    ref = reference["2026-12"]
    for row in proxy["rows"]:
        assert row["reference"]["value_minor"] == ref
        assert row["reference"]["coverage_bps"] == \
            row["proxy_minor"] * 10000 // ref
        assert "SYNTHETIC" in row["reference"]["label"]
    # No reference supplied: no ratio invented.
    bare = build_m1_proxy(entries)
    assert bare["reference"]["supplied"] is False
    for row in bare["rows"]:
        assert row["reference"]["value_minor"] is None
        assert row["reference"]["coverage_bps"] is None
    # Reference for another month only: December gets none (no
    # carrying a reference across months).
    other = build_m1_proxy(entries,
                           reference_monthly={"2026-11": ref},
                           reference_label="SYNTHETIC")
    assert all(r["reference"]["coverage_bps"] is None
               for r in other["rows"])


def test_proxy_exceeding_reference_is_flagged_not_capped(fixture):
    entries, _ref, _label = fixture
    tiny = build_m1_proxy(entries,
                          reference_monthly={"2026-12": 1},
                          reference_label="SYNTHETIC")
    assert all("PROXY_EXCEEDS_REFERENCE" in r["flags"]
               for r in tiny["rows"])
    assert all(r["reference"]["coverage_bps"] > 10000
               for r in tiny["rows"])


def test_exceptions_carried_through_per_institution_date(proxy):
    by_inst = {i["institution_id"]: i for i in proxy["institutions"]}
    assert by_inst["emulated-a"]["exceptions"] == []
    b_codes = {e["code"]
               for e in by_inst["emulated-b"]["exceptions"]}
    assert {"RECONCILIATION_BREAK", "SUSPENSE_OPEN",
            "MINIMUM_FLAG"} <= b_codes
    dated = {(r["date"], e["institution_id"], e["code"])
             for r in proxy["rows"] for e in r["exceptions"]}
    for inst in proxy["institutions"]:
        for exc in inst["exceptions"]:
            assert (exc["date"], inst["institution_id"],
                    exc["code"]) in dated
    assert "SUSPENSE_OPEN" in render_m1_proxy(proxy)


def test_single_institution_proxy_is_participating_system_only(fixture):
    entries, _ref, _label = fixture
    solo = build_m1_proxy(entries[:1])
    assert solo["participants"] == ["emulated-a"]
    assert all(r["coverage_state"] == "FULL" for r in solo["rows"])
    assert "participating-system" in solo["rows"][0]["proxy_label"]
    assert solo["is_bcb_m1"] is False


def test_fail_closed_cases(fixture):
    entries, _ref, _label = fixture
    with pytest.raises(ValueError):
        build_m1_proxy([])
    dup = [entries[0], dict(entries[1],
                            institution_id=entries[0]["institution_id"])]
    with pytest.raises(ValueError):
        build_m1_proxy(dup)
    same_bundle = [entries[0],
                   {"institution_id": "emulated-x",
                    "bundle": entries[0]["bundle"],
                    "attestation": None}]
    with pytest.raises(ValueError):
        build_m1_proxy(same_bundle)
    # Attestation bound to another bundle.
    bad = copy.deepcopy(entries[:2])
    bad[1]["attestation"] = audit_bundle(entries[0]["bundle"])
    with pytest.raises(ValueError):
        build_m1_proxy(bad)
    # Mixed currency inside one bundle.
    mixed = copy.deepcopy(entries[:2])
    mixed[1]["bundle"]["publications"][0]["object"]["currency"] = "USD"
    with pytest.raises(ValueError):
        build_m1_proxy(mixed)
    # Missing / float / negative proven deposits.
    for mutate in (
            lambda rec: rec.pop("demand_deposits_total"),
            lambda rec: rec.update(demand_deposits_total=1.5),
            lambda rec: rec.update(demand_deposits_total=-1)):
        broken = copy.deepcopy(entries[:1])
        rec = broken[0]["bundle"]["publications"][0]["object"][
            "reconciliation"]
        mutate(rec)
        with pytest.raises(ValueError):
            build_m1_proxy(broken)
    # Malformed reference series.
    for bad_ref in ({"2026-13": 100}, {"Dec 2026": 100},
                    {"2026-12": 0}, {"2026-12": 1.5},
                    {"2026-12": True}, [("2026-12", 100)]):
        with pytest.raises(ValueError):
            build_m1_proxy(entries[:1], reference_monthly=bad_ref)


def test_render_is_deterministic(proxy, fixture):
    _entries, reference, label = fixture
    text = render_m1_proxy(proxy)
    assert text == render_m1_proxy(proxy)
    assert text == render_m1_proxy(build_m1_proxy(
        emulated_fixture()[0], reference_monthly=reference,
        reference_label=label))
    assert "FICTIONAL - NOT A REAL BANK" in text
