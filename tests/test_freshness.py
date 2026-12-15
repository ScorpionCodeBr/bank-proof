"""Tests for the freshness policy (R4 two-axis model).

Boundaries (36h/7d snapshot, 7d attestation, 90d valuation),
STALE/MISSING inheritance recording, display precedence including
SUPERSEDED, and rejection of negative/non-finite/boolean ages.
Synthetic ages only; no bank data.
"""
import math

import pytest

from bankproof.freshness import (
    FRESH,
    MISSING,
    PRECEDENCE,
    STALE,
    FreshnessPolicy,
    classify_age,
    classify_attestation,
    classify_snapshot,
    classify_snapshot_age,
    classify_valuation,
    display_label,
    snapshot_label,
)


def test_snapshot_age_boundaries():
    assert classify_snapshot_age(0) == FRESH
    assert classify_snapshot_age(36) == FRESH
    assert classify_snapshot_age(36.5) == STALE
    assert classify_snapshot_age(168) == STALE
    assert classify_snapshot_age(168.5) == MISSING


def test_attestation_and_valuation_boundaries():
    assert classify_attestation(None) == MISSING
    assert classify_attestation(7) == FRESH
    assert classify_attestation(7.5) == STALE
    assert classify_valuation(None) == MISSING
    assert classify_valuation(90) == FRESH
    assert classify_valuation(90.5) == STALE


def test_negative_nonfinite_boolean_ages_rejected():
    for bad in (-1, math.nan, math.inf, True, "12"):
        with pytest.raises((TypeError, ValueError)):
            classify_snapshot_age(bad)
        with pytest.raises((TypeError, ValueError)):
            classify_attestation(bad)
        with pytest.raises((TypeError, ValueError)):
            classify_valuation(bad)


def test_inverted_thresholds_rejected():
    with pytest.raises(ValueError):
        classify_age(10, 168, 36)


def test_inheritance_records_every_bad_dependency_any_order():
    a = classify_snapshot(2, [("attestation", STALE), ("SGS", MISSING)])
    b = classify_snapshot(2, [("SGS", MISSING), ("attestation", STALE)])
    assert a.freshness == b.freshness == MISSING
    assert set(a.freshness_inherited_from) == {"attestation", "SGS"}
    assert set(b.freshness_inherited_from) == {"attestation", "SGS"}


def test_own_missing_still_records_stale_dependency():
    a = classify_snapshot(500, [("attestation", STALE)])
    assert a.freshness == MISSING
    assert a.freshness_inherited_from == ("attestation",)


def test_unknown_dependency_state_rejected():
    with pytest.raises(ValueError):
        classify_snapshot(2, [("SGS", "OLD")])


def test_display_precedence():
    assert PRECEDENCE == (MISSING, "SUPERSEDED", "DISPUTED", "FAIL",
                          "INCOMPLETE", STALE, "BUFFER_BREACH", "PASS")
    assert display_label(MISSING, "PASS") == MISSING
    assert display_label(FRESH, "SUPERSEDED") == "SUPERSEDED"
    assert display_label(STALE, "SUPERSEDED") == "SUPERSEDED"
    assert display_label(MISSING, "SUPERSEDED") == MISSING
    assert display_label(STALE, "PASS") == STALE
    assert display_label(FRESH, "PASS") == "PASS"
    with pytest.raises(ValueError):
        display_label(FRESH, "MAYBE")
    with pytest.raises(ValueError):
        display_label("OLD", "PASS")


def test_snapshot_label_and_custom_policy():
    label, assessment = snapshot_label(100, "PASS")
    assert label == STALE and assessment.freshness == STALE
    policy = FreshnessPolicy.from_dict(
        {"snapshot_max_age_pass_hours": 240,
         "snapshot_max_age_stale_hours": 720, "unknown_field": 1})
    assert classify_snapshot_age(200, policy) == FRESH
    assert policy.to_dict()["snapshot_max_age_pass_hours"] == 240
