"""Freshness policy (R4, v0.2 reference) — two-axis model.

Pure functions over a snapshot's age and the freshness of the
sources it depends on. No network, no data fetching: the ages are
inputs; the registry of Brazilian-source freshness (docs/10
section 10.29) belongs to the data counsellor and feeds this
module as ``dependencies``, it is not duplicated here.

Model (Council phase 2, C4 consensus, item 11 — R4):

* Two axes. Freshness in {FRESH, STALE, MISSING} x verdict in
  {PASS, BUFFER_BREACH, FAIL, INCOMPLETE, DISPUTED, SUPERSEDED},
  with ONE display label per snapshot and the precedence
  MISSING > SUPERSEDED > DISPUTED > FAIL > INCOMPLETE > STALE >
  BUFFER_BREACH > PASS. (SUPERSEDED joined the precedence in
  round 266: a replaced snapshot must display SUPERSEDED, never
  fall through to PASS; the council list omitted it.) The paper
  (section 3.2) carries the label and the precedence; the full
  model lives in docs/06 section 3.2.
* Thresholds are proposed defaults, not Basel rules, and are
  published as ``freshness_policy`` per deployment: snapshot
  PASS <= 36h, STALE 36h-7d, MISSING > 7d; attestations <= 7d;
  valuations <= 90d. Justification published with the policy:
  36h = daily cadence + 12h of publication tolerance (one missed
  day). The thresholds are parameters of the freshness check,
  never literals in the predicate.
* STALE inheritance: STALE is not PASS and not FAIL — it is the
  absence of a verdict. Any snapshot depending on a STALE source
  inherits STALE, transitively, with ``freshness_inherited_from``
  recording the source.
* The phase-1 shorthand "FAIL > 7d" is preserved only in this
  sense: under the two-axis model a snapshot older than the stale
  window is MISSING (absence of verdict), which outranks FAIL in
  display precedence — it can never display PASS.
* The honest claim is daily verified proof, never real time
  (R4): there is no freshness rule for hourly inputs in this
  module, and none is implied. Flow is real time (Pix/SPI);
  the proven stock is daily (paper section 7).
"""
import math
from dataclasses import dataclass

FRESH = "FRESH"
STALE = "STALE"
MISSING = "MISSING"

PASS = "PASS"
BUFFER_BREACH = "BUFFER_BREACH"
FAIL = "FAIL"
INCOMPLETE = "INCOMPLETE"
DISPUTED = "DISPUTED"
SUPERSEDED = "SUPERSEDED"

FRESHNESS_STATES = (FRESH, STALE, MISSING)
VERDICT_STATES = (PASS, BUFFER_BREACH, FAIL, INCOMPLETE, DISPUTED,
                  SUPERSEDED)

# Display precedence, highest first (C4 consensus, item 11;
# SUPERSEDED inserted round 266, see module docstring).
PRECEDENCE = (MISSING, SUPERSEDED, DISPUTED, FAIL, INCOMPLETE,
              STALE, BUFFER_BREACH, PASS)


@dataclass(frozen=True)
class FreshnessPolicy:
    """Published per deployment (spec/freshness-policy.example.json).
    Thresholds are defaults proposed by the council, not Basel
    rules; a deployment that changes them publishes the change
    with its justification."""
    policy_version: str = "0.2"
    snapshot_max_age_pass_hours: float = 36
    snapshot_max_age_stale_hours: float = 168  # 7 days
    attestation_max_age_days: float = 7
    valuation_max_age_days: float = 90
    publication_window_hours: float = 24
    anchor_type: str = "supervisor_mirror+public_ledger"
    justification: str = ("36h = daily cadence + 12h publication "
                          "tolerance (one missed day); 7d attestation "
                          "and 90d valuation windows are council "
                          "defaults, not Basel rules.")

    def to_dict(self) -> dict:
        return {"policy_version": self.policy_version,
                "snapshot_max_age_pass_hours":
                    self.snapshot_max_age_pass_hours,
                "snapshot_max_age_stale_hours":
                    self.snapshot_max_age_stale_hours,
                "attestation_max_age_days": self.attestation_max_age_days,
                "valuation_max_age_days": self.valuation_max_age_days,
                "publication_window_hours": self.publication_window_hours,
                "anchor_type": self.anchor_type,
                "justification": self.justification}

    @classmethod
    def from_dict(cls, d: dict) -> "FreshnessPolicy":
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in d.items() if k in known})


@dataclass(frozen=True)
class FreshnessAssessment:
    """Result of classifying one snapshot's freshness."""
    freshness: str
    freshness_inherited_from: tuple = ()
    reasons: tuple = ()


def _check_number(value, name: str) -> float:
    """Ages and thresholds must be finite, non-negative numbers.
    Booleans are rejected (``True`` is not an age of 1), as are
    NaN/infinity, which would otherwise classify silently."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number, got {value!r}")
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{name} cannot be negative or non-finite")
    return value


def classify_age(age_hours: float, pass_hours: float,
                 stale_hours: float) -> str:
    """One age against two thresholds: FRESH / STALE / MISSING."""
    _check_number(age_hours, "age")
    _check_number(pass_hours, "pass threshold")
    _check_number(stale_hours, "stale threshold")
    if pass_hours > stale_hours:
        raise ValueError("pass threshold cannot exceed stale threshold")
    if age_hours <= pass_hours:
        return FRESH
    if age_hours <= stale_hours:
        return STALE
    return MISSING


def classify_snapshot_age(age_hours: float,
                          policy: FreshnessPolicy = FreshnessPolicy()
                          ) -> str:
    """Snapshot freshness from its own age alone (36h / 7d)."""
    return classify_age(age_hours, policy.snapshot_max_age_pass_hours,
                        policy.snapshot_max_age_stale_hours)


def classify_attestation(age_days: float,
                         policy: FreshnessPolicy = FreshnessPolicy()
                         ) -> str:
    """Attestation freshness (<= 7d FRESH, older STALE, absent MISSING).
    ``age_days=None`` means no attestation was supplied."""
    if age_days is None:
        return MISSING
    _check_number(age_days, "attestation age")
    _check_number(policy.attestation_max_age_days,
                  "attestation threshold")
    return FRESH if age_days <= policy.attestation_max_age_days else STALE


def classify_valuation(age_days: float,
                       policy: FreshnessPolicy = FreshnessPolicy()
                       ) -> str:
    """Valuation freshness (<= 90d FRESH, older STALE, absent MISSING)."""
    if age_days is None:
        return MISSING
    _check_number(age_days, "valuation age")
    _check_number(policy.valuation_max_age_days, "valuation threshold")
    return FRESH if age_days <= policy.valuation_max_age_days else STALE


def classify_snapshot(age_hours: float,
                      dependencies: list[tuple[str, str]] | None = None,
                      policy: FreshnessPolicy = FreshnessPolicy()
                      ) -> FreshnessAssessment:
    """Freshness of a snapshot: its own age, plus STALE inheritance
    from every source it depends on. ``dependencies`` is a list of
    (source_name, freshness) pairs, e.g. ("attestation", "STALE")
    or ("SGS", "FRESH"). A MISSING dependency makes the snapshot
    MISSING; a STALE dependency makes it STALE, with the source
    recorded in ``freshness_inherited_from``. Inheritance is
    transitive: the caller passes the already-inherited freshness
    of each upstream source, so the chain is recorded hop by hop."""
    own = classify_snapshot_age(age_hours, policy)
    reasons = [f"snapshot age {age_hours}h -> {own}"]
    inherited_from: list[str] = []
    worst = own
    for source, state in (dependencies or []):
        if state not in FRESHNESS_STATES:
            raise ValueError(f"unknown freshness state {state!r} "
                             f"for source {source!r}")
        # Every non-FRESH dependency is recorded, whatever the
        # order and whatever the snapshot's own state: the record
        # must not depend on which bad source came first.
        if state == MISSING:
            worst = MISSING
            inherited_from.append(source)
            reasons.append(f"dependency {source} is MISSING")
        elif state == STALE:
            if worst == FRESH:
                worst = STALE
            inherited_from.append(source)
            reasons.append(f"dependency {source} is STALE")
    return FreshnessAssessment(freshness=worst,
                               freshness_inherited_from=tuple(inherited_from),
                               reasons=tuple(reasons))


def display_label(freshness: str, verdict: str) -> str:
    """The single display label for a snapshot, from the two axes,
    by the precedence MISSING > SUPERSEDED > DISPUTED > FAIL >
    INCOMPLETE > STALE > BUFFER_BREACH > PASS. A STALE snapshot
    never displays PASS (STALE is the absence of a verdict); a
    MISSING snapshot never displays anything but MISSING; a
    replaced snapshot displays SUPERSEDED, never PASS."""
    if freshness not in FRESHNESS_STATES:
        raise ValueError(f"unknown freshness state {freshness!r}")
    if verdict not in VERDICT_STATES:
        raise ValueError(f"unknown verdict {verdict!r}")
    if freshness == MISSING:
        return MISSING
    if verdict == SUPERSEDED:
        return SUPERSEDED
    if verdict == DISPUTED:
        return DISPUTED
    if verdict == FAIL:
        return FAIL
    if verdict == INCOMPLETE:
        return INCOMPLETE
    if freshness == STALE:
        return STALE
    if verdict == BUFFER_BREACH:
        return BUFFER_BREACH
    return PASS


def snapshot_label(age_hours: float, verdict: str,
                   dependencies: list[tuple[str, str]] | None = None,
                   policy: FreshnessPolicy = FreshnessPolicy()
                   ) -> tuple[str, FreshnessAssessment]:
    """Convenience: classify a snapshot and return its display
    label together with the freshness assessment."""
    assessment = classify_snapshot(age_hours, dependencies, policy)
    return display_label(assessment.freshness, verdict), assessment
