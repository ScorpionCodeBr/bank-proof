"""Generate freshness cross-implementation vectors (Python reference).

Run from the repo root:
    PYTHONPATH=src python3 impl-js/generate_freshness_vectors.py
Writes impl-js/freshness-crosscheck.json. The JavaScript test
(impl-js/test.mjs) runs impl-js/freshness.mjs on every case and must
reproduce the Python freshness, inherited-from record, reasons,
display label, attestation/valuation classification and the full
3x6 display-label matrix; disagreement is a bug, publicly.
Synthetic ages only; no bank data.
"""
import json
from pathlib import Path

from bankproof.freshness import (
    FRESHNESS_STATES,
    VERDICT_STATES,
    FreshnessPolicy,
    classify_attestation,
    classify_valuation,
    display_label,
    snapshot_label,
)

# (name, age_hours, verdict, dependencies, policy overrides or None)
CASES = [
    ("fresh_pass", 12, "PASS", [], None),
    ("boundary_36h_fresh", 36, "PASS", [], None),
    ("just_past_36h_stale", 36.5, "PASS", [], None),
    ("boundary_168h_stale", 168, "PASS", [], None),
    ("just_past_168h_missing", 168.5, "PASS", [], None),
    ("missing_beats_fail", 500, "FAIL", [], None),
    ("stale_never_pass", 100, "PASS", [], None),
    ("stale_buffer_breach_shows_stale", 100, "BUFFER_BREACH", [], None),
    ("fresh_buffer_breach", 1, "BUFFER_BREACH", [], None),
    ("fresh_fail", 1, "FAIL", [], None),
    ("fresh_incomplete", 1, "INCOMPLETE", [], None),
    ("fresh_disputed", 1, "DISPUTED", [], None),
    ("fresh_superseded_never_pass", 1, "SUPERSEDED", [], None),
    ("stale_superseded", 100, "SUPERSEDED", [], None),
    ("missing_superseded_shows_missing", 500, "SUPERSEDED", [], None),
    ("inherit_stale_attestation", 2, "PASS",
     [["attestation", "STALE"]], None),
    ("inherit_missing_source", 2, "PASS",
     [["SGS", "MISSING"]], None),
    ("inherit_stale_then_missing", 2, "PASS",
     [["attestation", "STALE"], ["SGS", "MISSING"]], None),
    ("inherit_missing_then_stale_recorded", 2, "PASS",
     [["SGS", "MISSING"], ["attestation", "STALE"]], None),
    ("own_missing_stale_dep_recorded", 500, "PASS",
     [["attestation", "STALE"]], None),
    ("own_stale_missing_dep", 100, "PASS",
     [["valuation", "MISSING"]], None),
    ("fresh_dependencies_no_inherit", 2, "PASS",
     [["attestation", "FRESH"], ["SGS", "FRESH"]], None),
    ("custom_policy_tighter", 30, "PASS", [],
     {"snapshot_max_age_pass_hours": 24,
      "snapshot_max_age_stale_hours": 72}),
    ("custom_policy_looser", 200, "PASS", [],
     {"snapshot_max_age_pass_hours": 240,
      "snapshot_max_age_stale_hours": 720}),
]

ATTESTATION_AGES = [None, 0, 7, 7.5, 30]
VALUATION_AGES = [None, 0, 90, 90.5, 365]


def main() -> None:
    cases = []
    for name, age, verdict, deps, overrides in CASES:
        policy = (FreshnessPolicy.from_dict(overrides)
                  if overrides else FreshnessPolicy())
        label, assessment = snapshot_label(
            age, verdict, [tuple(d) for d in deps], policy)
        cases.append({
            "name": name,
            "age_hours": age,
            "verdict": verdict,
            "dependencies": deps,
            "policy": overrides,
            "expected_label": label,
            "expected_freshness": assessment.freshness,
            "expected_inherited_from":
                list(assessment.freshness_inherited_from),
            "expected_reasons": list(assessment.reasons),
        })
    out = {
        "cases": cases,
        "attestation": [
            {"age_days": a, "expected": classify_attestation(a)}
            for a in ATTESTATION_AGES],
        "valuation": [
            {"age_days": a, "expected": classify_valuation(a)}
            for a in VALUATION_AGES],
        "display_matrix": [
            {"freshness": f, "verdict": v,
             "expected": display_label(f, v)}
            for f in FRESHNESS_STATES for v in VERDICT_STATES],
        "default_policy": FreshnessPolicy().to_dict(),
    }
    path = Path(__file__).with_name("freshness-crosscheck.json")
    path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    labels = {}
    for c in cases:
        labels[c["expected_label"]] = labels.get(c["expected_label"], 0) + 1
    print(f"wrote {path.name}: {len(cases)} cases, labels {labels}, "
          f"matrix {len(out['display_matrix'])}")


if __name__ == "__main__":
    main()
