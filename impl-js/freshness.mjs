// Freshness policy (R4, v0.2) — JavaScript mirror of
// src/bankproof/freshness.py. Two-axis model: freshness in
// {FRESH, STALE, MISSING} x verdict in {PASS, BUFFER_BREACH, FAIL,
// INCOMPLETE, DISPUTED, SUPERSEDED}, one display label per snapshot
// by the precedence MISSING > SUPERSEDED > DISPUTED > FAIL >
// INCOMPLETE > STALE > BUFFER_BREACH > PASS. Thresholds are
// proposed defaults published per deployment as `freshness_policy`,
// not Basel rules: snapshot PASS <= 36h, STALE 36h-7d, MISSING > 7d;
// attestations <= 7d; valuations <= 90d. STALE is the absence of a
// verdict and is inherited transitively from dependencies. The
// honest claim is daily verified proof, never real time.
//
// Policy objects keep the Python/JSON snake_case field names so a
// published freshness_policy parses identically in both
// implementations. Reason strings match Python's, except that an
// integral float age prints as "36" here and "36.0" in Python;
// reasons are diagnostics, never committed or hashed.

export const FRESH = "FRESH";
export const STALE = "STALE";
export const MISSING = "MISSING";

export const PASS = "PASS";
export const BUFFER_BREACH = "BUFFER_BREACH";
export const FAIL = "FAIL";
export const INCOMPLETE = "INCOMPLETE";
export const DISPUTED = "DISPUTED";
export const SUPERSEDED = "SUPERSEDED";

export const FRESHNESS_STATES = Object.freeze([FRESH, STALE, MISSING]);
export const VERDICT_STATES = Object.freeze(
  [PASS, BUFFER_BREACH, FAIL, INCOMPLETE, DISPUTED, SUPERSEDED]);

// Display precedence, highest first (C4 consensus, item 11;
// SUPERSEDED inserted round 266 — a replaced snapshot must display
// SUPERSEDED, never fall through to PASS).
export const PRECEDENCE = Object.freeze(
  [MISSING, SUPERSEDED, DISPUTED, FAIL, INCOMPLETE, STALE,
   BUFFER_BREACH, PASS]);

export const DEFAULT_POLICY = Object.freeze({
  policy_version: "0.2",
  snapshot_max_age_pass_hours: 36,
  snapshot_max_age_stale_hours: 168, // 7 days
  attestation_max_age_days: 7,
  valuation_max_age_days: 90,
  publication_window_hours: 24,
  anchor_type: "supervisor_mirror+public_ledger",
  justification: "36h = daily cadence + 12h publication " +
    "tolerance (one missed day); 7d attestation " +
    "and 90d valuation windows are council " +
    "defaults, not Basel rules.",
});

const POLICY_FIELDS = Object.keys(DEFAULT_POLICY);

// Mirror of FreshnessPolicy.from_dict: known fields only, unknown
// fields ignored; values are validated when classified against.
export function policyFromDict(d) {
  if (d === null || typeof d !== "object" || Array.isArray(d)) {
    throw new TypeError(`policy must be an object, got ${d}`);
  }
  const policy = { ...DEFAULT_POLICY };
  for (const field of POLICY_FIELDS) {
    if (Object.hasOwn(d, field)) policy[field] = d[field];
  }
  return Object.freeze(policy);
}

export function policyToDict(policy = DEFAULT_POLICY) {
  const out = {};
  for (const field of POLICY_FIELDS) out[field] = policy[field];
  return out;
}

function checkNumber(value, name) {
  // Ages and thresholds must be finite, non-negative numbers;
  // NaN/infinity would otherwise classify silently.
  if (typeof value !== "number") {
    throw new TypeError(`${name} must be a number, got ${value}`);
  }
  if (!Number.isFinite(value) || value < 0) {
    throw new RangeError(`${name} cannot be negative or non-finite`);
  }
  return value;
}

export function classifyAge(ageHours, passHours, staleHours) {
  checkNumber(ageHours, "age");
  checkNumber(passHours, "pass threshold");
  checkNumber(staleHours, "stale threshold");
  if (passHours > staleHours) {
    throw new RangeError(
      "pass threshold cannot exceed stale threshold");
  }
  if (ageHours <= passHours) return FRESH;
  if (ageHours <= staleHours) return STALE;
  return MISSING;
}

export function classifySnapshotAge(ageHours, policy = DEFAULT_POLICY) {
  return classifyAge(ageHours, policy.snapshot_max_age_pass_hours,
                     policy.snapshot_max_age_stale_hours);
}

// ageDays null/undefined means no attestation was supplied.
export function classifyAttestation(ageDays, policy = DEFAULT_POLICY) {
  if (ageDays === null || ageDays === undefined) return MISSING;
  checkNumber(ageDays, "attestation age");
  checkNumber(policy.attestation_max_age_days, "attestation threshold");
  return ageDays <= policy.attestation_max_age_days ? FRESH : STALE;
}

export function classifyValuation(ageDays, policy = DEFAULT_POLICY) {
  if (ageDays === null || ageDays === undefined) return MISSING;
  checkNumber(ageDays, "valuation age");
  checkNumber(policy.valuation_max_age_days, "valuation threshold");
  return ageDays <= policy.valuation_max_age_days ? FRESH : STALE;
}

// dependencies: array of [sourceName, freshness] pairs, e.g.
// ["attestation", "STALE"]. A MISSING dependency makes the snapshot
// MISSING; a STALE dependency makes it STALE. Every non-FRESH
// dependency is recorded in freshness_inherited_from, whatever the
// order. Inheritance is transitive: the caller passes the
// already-inherited freshness of each upstream source.
export function classifySnapshot(ageHours, dependencies = null,
                                 policy = DEFAULT_POLICY) {
  const own = classifySnapshotAge(ageHours, policy);
  const reasons = [`snapshot age ${ageHours}h -> ${own}`];
  const inheritedFrom = [];
  let worst = own;
  for (const dep of dependencies ?? []) {
    if (!Array.isArray(dep) || dep.length !== 2) {
      throw new TypeError(
        `dependency must be a [source, freshness] pair, got ${dep}`);
    }
    const [source, state] = dep;
    if (!FRESHNESS_STATES.includes(state)) {
      throw new RangeError(
        `unknown freshness state '${state}' for source '${source}'`);
    }
    if (state === MISSING) {
      worst = MISSING;
      inheritedFrom.push(source);
      reasons.push(`dependency ${source} is MISSING`);
    } else if (state === STALE) {
      if (worst === FRESH) worst = STALE;
      inheritedFrom.push(source);
      reasons.push(`dependency ${source} is STALE`);
    }
  }
  return {
    freshness: worst,
    freshness_inherited_from: inheritedFrom,
    reasons,
  };
}

export function displayLabel(freshness, verdict) {
  if (!FRESHNESS_STATES.includes(freshness)) {
    throw new RangeError(`unknown freshness state '${freshness}'`);
  }
  if (!VERDICT_STATES.includes(verdict)) {
    throw new RangeError(`unknown verdict '${verdict}'`);
  }
  if (freshness === MISSING) return MISSING;
  if (verdict === SUPERSEDED) return SUPERSEDED;
  if (verdict === DISPUTED) return DISPUTED;
  if (verdict === FAIL) return FAIL;
  if (verdict === INCOMPLETE) return INCOMPLETE;
  if (freshness === STALE) return STALE;
  if (verdict === BUFFER_BREACH) return BUFFER_BREACH;
  return PASS;
}

export function snapshotLabel(ageHours, verdict, dependencies = null,
                              policy = DEFAULT_POLICY) {
  const assessment = classifySnapshot(ageHours, dependencies, policy);
  return [displayLabel(assessment.freshness, verdict), assessment];
}
