// BankProof — Basel III ratio checks, second implementation (JS).
//
// Mirror of src/bankproof/ratios.py check_snapshot_v2() and helpers:
// effective CET1 minimum (4.5% + conservation + CCyB + SIB + P2R),
// output floor by jurisdiction (Brazil 72.5% flat on the credit-IRB
// parcel, Res. BCB 303/2023 art. 34; Basel RBC90 calendar is one
// jurisdiction among others, never the default), leverage/LCR/NSFR
// minima, 30-day anti-window-dressing minima, Invariant 10b dual
// basis, and the four-state verdict PASS / BUFFER_BREACH / FAIL /
// INCOMPLETE (buffer breach restricts distributions, Basel
// RBC30.2-30.4; it is not a breach of the minimum, RBC30.3).
//
// Exact arithmetic only: amounts are decimal strings (or safe
// integers / bigints) parsed to BigInt coefficient x 10^exp. No
// binary float ever touches a comparison — a non-integer JS number
// is rejected, because the published decimal is what must be
// checked, not its nearest double (same rule as Python _dec, which
// converts floats through str(); here the caller passes the string).
// Ratio-vs-minimum comparisons cross-multiply exactly instead of
// dividing, so a boundary case (CET1 exactly at the effective
// minimum) is decided exactly in both implementations.
//
// Input: plain object with the Python Snapshot field names
// (snake_case). Missing mandatory declared fields are INCOMPLETE,
// never silently 0. Synthetic data only; this checks reported
// numbers against stated rules, not input honesty.

export const FLOOR_SCHEDULE = {
  "Basel-RBC90": { 2023: 5000, 2024: 5500, 2025: 6000,
                   2026: 6500, 2027: 7000, 2028: 7250 },
  "BR": { "credit-IRB": 7250 },
  "EU-CRR3": { 2025: 5000, 2026: 5500, 2027: 6000,
               2028: 6500, 2029: 7000, 2030: 7250 },
  "UK-PRA": { 2027: 6000, 2028: 6500, 2029: 7000, 2030: 7250 },
};
export const CET1_MIN_BPS = 450;

// --- exact decimal: {c: BigInt coefficient, e: exp10} --------------
const DEC_RE = /^([+-]?)(?:([0-9]+)(?:\.([0-9]*))?|\.([0-9]+))(?:[eE]([+-]?[0-9]+))?$/;

export function parseDecimal(value, what = "amount") {
  if (value === null || value === undefined) return null;
  if (typeof value === "bigint") return norm({ c: value, e: 0 });
  if (typeof value === "number") {
    if (!Number.isSafeInteger(value))
      throw new TypeError(`${what}: non-integer number ${value} has no exact ` +
        "decimal reading; pass the published decimal as a string");
    return norm({ c: BigInt(value), e: 0 });
  }
  if (typeof value !== "string")
    throw new TypeError(`${what}: not an amount: ${JSON.stringify(value)}`);
  const m = DEC_RE.exec(value.trim());
  if (!m) throw new TypeError(`${what}: not a decimal: ${JSON.stringify(value)}`);
  const intPart = m[2] ?? "";
  const fracPart = m[3] ?? m[4] ?? "";
  let c = BigInt((intPart + fracPart) || "0");
  if (m[1] === "-") c = -c;
  const e = (m[5] ? parseInt(m[5], 10) : 0) - fracPart.length;
  return norm({ c, e });
}

function norm(d) {
  let { c, e } = d;
  if (c === 0n) return { c: 0n, e: 0 };
  while (c % 10n === 0n) { c /= 10n; e++; }
  return { c, e };
}

const pow10 = (n) => 10n ** BigInt(n);
function align(a, b) {
  const e = Math.min(a.e, b.e);
  return [a.c * pow10(a.e - e), b.c * pow10(b.e - e), e];
}
const dAdd = (a, b) => { const [x, y, e] = align(a, b); return norm({ c: x + y, e }); };
const dSub = (a, b) => dAdd(a, { c: -b.c, e: b.e });
const dMul = (a, b) => norm({ c: a.c * b.c, e: a.e + b.e });
const dCmp = (a, b) => { const [x, y] = align(a, b); return x < y ? -1 : x > y ? 1 : 0; };
const dAbs = (a) => ({ c: a.c < 0n ? -a.c : a.c, e: a.e });
const ZERO = { c: 0n, e: 0 };
const dec = (s) => parseDecimal(s);

/** Normalized decimal string, e.g. "480000000", "0.07", "-1.5". */
export function decimalToString(d) {
  if (d === null) return null;
  const { c, e } = norm(d);
  const sign = c < 0n ? "-" : "";
  const digits = (c < 0n ? -c : c).toString();
  if (e >= 0) return sign + digits + "0".repeat(e);
  const point = digits.length + e;
  if (point > 0) return `${sign}${digits.slice(0, point)}.${digits.slice(point)}`;
  return `${sign}0.${"0".repeat(-point)}${digits}`;
}

// num/den >= min  <=>  num >= min*den   (den > 0; exact, no division)
const ratioAtLeast = (num, den, min) =>
  den !== null && dCmp(den, ZERO) > 0 && dCmp(num, dMul(min, den)) >= 0;
const ratioBelow = (num, den, min) =>
  den !== null && dCmp(den, ZERO) > 0 && dCmp(num, dMul(min, den)) < 0;

// --- snapshot field access -------------------------------------------
const AMOUNT_FIELDS = [
  "assets_total", "liabilities_total", "equity_total", "cet1", "tier1",
  "total_capital", "rwa", "total_exposure", "hqla",
  "net_cash_outflows_30d", "available_stable_funding",
  "required_stable_funding", "rwa_standardised", "rwa_pre_floor",
  "rwa_irb_credit", "cet1_avg_30d", "cet1_min_30d", "lcr_avg_30d",
  "lcr_min_30d", "unrealised_loss_total", "cet1_fair",
];
const LEGACY_DEFAULTS = {
  cet1_min: "0.045", tier1_min: "0.06", total_capital_min: "0.08",
  leverage_min: "0.03", lcr_min: "1", nsfr_min: "1", epsilon: "1e-9",
};
const BPS_FIELDS = [
  "buffer_conservation_bps", "ccyb_bps", "ccyb_br_bps",
  "sib_surcharge_bps", "p2r_cet1_bps", "floor_factor_bps",
  "leverage_min_bps",
];

function readSnapshot(input) {
  const s = { ...input };
  for (const f of AMOUNT_FIELDS) s[f] = parseDecimal(input[f] ?? null, f);
  for (const [f, dflt] of Object.entries(LEGACY_DEFAULTS))
    s[f] = parseDecimal(input[f] ?? dflt, f);
  for (const f of BPS_FIELDS) {
    const v = input[f] ?? null;
    // Strictness: a bps field that is not a safe integer counts as
    // not declared (INCOMPLETE), never coerced.
    s[f] = Number.isSafeInteger(v) ? v : null;
  }
  return s;
}

const REQUIRED_DECLARED = [
  "buffer_conservation_bps", "ccyb_bps", "ccyb_br_bps",
  "sib_surcharge_bps", "p2r_cet1_bps", "rwa_standardised",
  "rwa_pre_floor", "floor_factor_bps", "floor_asof_date",
  "floor_scope", "uses_internal_models", "transitional_cap_applied",
  "jurisdiction", "framework_version", "leverage_min_bps",
  "leverage_basis", "leverage_numerator", "consolidation_scope",
  "cet1_avg_30d", "cet1_min_30d", "lcr_avg_30d", "lcr_min_30d",
  "unrealised_loss_total", "cet1_fair", "valuation_date",
  "valuation_basis",
];

function missingFields(s) {
  const missing = REQUIRED_DECLARED.filter(
    (f) => s[f] === null || s[f] === undefined);
  if (s.p2r_cet1_bps !== null && !s.p2r_source) missing.push("p2r_source");
  if (s.jurisdiction === "BR" && s.floor_scope === "irb_credit_parcel"
      && s.uses_internal_models && s.rwa_irb_credit === null)
    missing.push("rwa_irb_credit");
  return missing;
}

export function effectiveMinima(input) {
  const s = readSnapshot(input);
  const fields = [s.buffer_conservation_bps, s.ccyb_bps,
                  s.sib_surcharge_bps, s.p2r_cet1_bps];
  if (fields.some((v) => v === null)) return null;
  const bps = CET1_MIN_BPS + fields.reduce((a, b) => a + b, 0);
  const hardBps = CET1_MIN_BPS + s.p2r_cet1_bps;
  return { cet1_min_bps: bps, cet1_min: decimalToString({ c: BigInt(bps), e: -4 }),
           cet1_hard_min_bps: hardBps,
           cet1_hard_min: decimalToString({ c: BigInt(hardBps), e: -4 }),
           tier1_min: "0.06", total_capital_min: "0.08" };
}

export function floorFactorFor(jurisdiction, asofDate) {
  const table = FLOOR_SCHEDULE[jurisdiction];
  if (!table) return null;
  if ("credit-IRB" in table) return table["credit-IRB"];
  if (!asofDate) return null;
  const year = parseInt(String(asofDate).slice(0, 4), 10);
  if (!Number.isInteger(year)) return null;
  if (year in table) return table[year];
  const years = Object.keys(table).map(Number).sort((a, b) => a - b);
  if (year > years[years.length - 1]) return table[years[years.length - 1]];
  return null;
}

function checkFloorDeclaration(s) {
  if (!s.jurisdiction || !(s.jurisdiction in FLOOR_SCHEDULE))
    return [false, `jurisdiction ${JSON.stringify(s.jurisdiction)} not in ` +
      "FLOOR_SCHEDULE (unknown jurisdiction is INCOMPLETE, never defaulted to Basel)"];
  if (!["total", "irb_credit_parcel"].includes(s.floor_scope))
    return [false, `floor_scope ${JSON.stringify(s.floor_scope)} must be 'total' or 'irb_credit_parcel'`];
  if (s.jurisdiction === "BR" && s.floor_scope !== "irb_credit_parcel")
    return [false, "Brazilian floor applies to the credit-IRB parcel " +
      "(Res. BCB 303/2023, art. 34), not to total RWA"];
  if (s.jurisdiction !== "BR" && s.floor_scope !== "total")
    return [false, `floor for ${s.jurisdiction} applies to total RWA ` +
      "(Basel RBC20/RBC90), not to a parcel"];
  const expected = floorFactorFor(s.jurisdiction, s.floor_asof_date);
  if (expected === null)
    return [false, `no scheduled floor factor for ${s.jurisdiction} at ${s.floor_asof_date} (FLOOR_SCHEDULE)`];
  if (s.floor_factor_bps !== expected)
    return [false, `declared floor factor ${s.floor_factor_bps} bps disagrees ` +
      `with FLOOR_SCHEDULE for ${s.jurisdiction} at ${s.floor_asof_date}: ${expected} bps`];
  return [true, `declared floor factor ${s.floor_factor_bps} bps matches ` +
    `FLOOR_SCHEDULE for ${s.jurisdiction} at ${s.floor_asof_date}`];
}

function flooredRwaDec(s) {
  if (s.rwa_pre_floor === null || s.rwa_standardised === null
      || s.floor_factor_bps === null) return null;
  const floor = dMul({ c: BigInt(s.floor_factor_bps), e: -4 }, s.rwa_standardised);
  return dCmp(s.rwa_pre_floor, floor) >= 0 ? s.rwa_pre_floor : floor;
}
export function flooredRwa(input) {
  return decimalToString(flooredRwaDec(readSnapshot(input)));
}

function checkOutputFloor(s) {
  const [ok, reason] = checkFloorDeclaration(s);
  if (!ok) return [null, `${reason} (INCOMPLETE)`];
  if (s.uses_internal_models === null || s.uses_internal_models === undefined)
    return [null, "uses_internal_models not declared (INCOMPLETE)"];
  if (!s.uses_internal_models)
    return [true, "standardised-only bank; output floor binds trivially"];
  const floored = flooredRwaDec(s);
  if (floored === null) return [null, "missing floor inputs (INCOMPLETE)"];
  if (s.floor_scope === "irb_credit_parcel") {
    if (s.rwa_irb_credit === null)
      return [null, "reported IRB credit parcel (rwa_irb_credit) missing (INCOMPLETE)"];
    if (dCmp(s.rwa_irb_credit, floored) < 0)
      return [false, `reported IRB credit parcel ${decimalToString(s.rwa_irb_credit)} ` +
        `below floored parcel ${decimalToString(floored)} (factor ${s.floor_factor_bps} bps)`];
    return [true, "reported IRB credit parcel at or above floored parcel"];
  }
  if (dCmp(s.rwa, floored) < 0)
    return [false, `reported RWA ${decimalToString(s.rwa)} below floored RWA ` +
      `${decimalToString(floored)} (factor ${s.floor_factor_bps} bps)`];
  return [true, "reported RWA at or above floored RWA"];
}

/**
 * Full snapshot v0.2 check — mirror of ratios.py check_snapshot_v2.
 * Returns {status, checks:[{name,passed}], reasons, flags,
 * effective_cet1_min_bps, cet1_hard_min_bps, floored_rwa}.
 */
export function checkSnapshotV2(input) {
  const s = readSnapshot(input);
  const reasons = [], flags = [], checks = [];
  const minima = effectiveMinima(input);
  const floored = flooredRwaDec(s);
  const effMin = minima ? dec(minima.cet1_min) : null;
  const hardMin = minima ? dec(minima.cet1_hard_min) : null;
  const out = (status) => ({
    status, checks, reasons, flags,
    effective_cet1_min_bps: minima?.cet1_min_bps ?? null,
    cet1_hard_min_bps: minima?.cet1_hard_min_bps ?? null,
    floored_rwa: decimalToString(floored),
  });

  const liabEquity = dAdd(s.liabilities_total, s.equity_total);
  const scale = dCmp(dAbs(s.assets_total), dAbs(liabEquity)) >= 0
    ? dAbs(s.assets_total) : dAbs(liabEquity);
  const tolerance = dMul(s.epsilon, scale);
  const diff = dSub(s.assets_total, liabEquity);
  const identityOk = dCmp(dAbs(diff), tolerance) <= 0;
  checks.push({ name: "balance-sheet identity  A = L + E", passed: identityOk });

  const leverageNum = s.leverage_numerator === "cet1" ? s.cet1 : s.tier1;
  const levMin = s.leverage_min_bps !== null
    ? { c: BigInt(s.leverage_min_bps), e: -4 } : s.leverage_min;
  for (const [name, num, den, minimum] of [
    ["CET1 / RWA", s.cet1, s.rwa, effMin ?? s.cet1_min],
    ["Tier 1 / RWA", s.tier1, s.rwa, dec("0.06")],
    ["Total capital / RWA", s.total_capital, s.rwa, dec("0.08")],
    ["Leverage  numerator / exposure", leverageNum, s.total_exposure, levMin],
    ["LCR  HQLA / outflows (30d)", s.hqla, s.net_cash_outflows_30d, dec("1")],
    ["NSFR  ASF / RSF", s.available_stable_funding, s.required_stable_funding, dec("1")],
  ]) checks.push({ name, passed: ratioAtLeast(num, den, minimum) });
  if (s.cet1_fair !== null)
    checks.push({ name: "CET1 (fair value) / RWA",
      passed: effMin !== null && ratioAtLeast(s.cet1_fair, s.rwa, effMin) });

  // INCOMPLETE gates first: a missing declaration is not pass/fail.
  const incomplete = [];
  const missing = missingFields(s);
  if (missing.length)
    incomplete.push(`missing mandatory declared fields: ${missing.join(", ")}`);
  for (const [name, den] of [["RWA", s.rwa], ["total exposure", s.total_exposure],
      ["net cash outflows (30d)", s.net_cash_outflows_30d],
      ["required stable funding", s.required_stable_funding]])
    if (dCmp(den, ZERO) <= 0)
      incomplete.push(`denominator <= 0: ${name} = ${decimalToString(den)}`);
  if (s.rwa_pre_floor !== null && dCmp(s.rwa_pre_floor, ZERO) <= 0)
    incomplete.push(`denominator <= 0: rwa_pre_floor = ${decimalToString(s.rwa_pre_floor)}`);
  if (s.rwa_standardised !== null && dCmp(s.rwa_standardised, ZERO) <= 0)
    incomplete.push(`denominator <= 0: rwa_standardised = ${decimalToString(s.rwa_standardised)}`);
  const [floorDeclOk, floorDeclReason] = checkFloorDeclaration(s);
  if (!floorDeclOk) incomplete.push(`floor declaration: ${floorDeclReason}`);
  if (s.leverage_basis === "individual" && s.leverage_numerator !== "cet1")
    incomplete.push("leverage basis 'individual' (BR, Res. CMN 5.223/2025 " +
      `art. 3) requires numerator 'cet1' (Capital Principal), not ${JSON.stringify(s.leverage_numerator)}`);
  if (["consolidated", "subconsolidated"].includes(s.leverage_basis)
      && s.leverage_numerator !== null && s.leverage_numerator !== undefined
      && s.leverage_numerator !== "tier1")
    incomplete.push(`leverage basis ${JSON.stringify(s.leverage_basis)} requires ` +
      `numerator 'tier1', not ${JSON.stringify(s.leverage_numerator)}`);
  if (s.valuation_basis !== null && s.valuation_basis !== undefined
      && !["gross", "net_of_deferred_tax"].includes(s.valuation_basis))
    incomplete.push(`valuation_basis ${JSON.stringify(s.valuation_basis)} must be ` +
      "'gross' or 'net_of_deferred_tax'");
  if (incomplete.length) { reasons.push(...incomplete); return out("INCOMPLETE"); }

  const [floorPass, floorDetail] = checkOutputFloor(s);
  if (floorPass === null) {
    reasons.push(`output floor: ${floorDetail}`);
    return out("INCOMPLETE");
  }

  const failed = [];
  if (!identityOk)
    failed.push(`balance-sheet identity broken: |A-(L+E)|=${decimalToString(dAbs(diff))} ` +
      `> epsilon*scale=${decimalToString(tolerance)}`);
  if (ratioBelow(s.cet1, s.rwa, hardMin))
    failed.push("CET1 below hard minimum (4.5% + P2R)");
  if (ratioBelow(s.tier1, s.rwa, dec("0.06"))) failed.push("Tier 1 below 6%");
  if (ratioBelow(s.total_capital, s.rwa, dec("0.08")))
    failed.push("Total capital below 8%");
  if (ratioBelow(leverageNum, s.total_exposure, levMin))
    failed.push(`Leverage below minimum (basis ${s.leverage_basis}, ` +
      `numerator ${s.leverage_numerator})`);
  if (ratioBelow(s.hqla, s.net_cash_outflows_30d, dec("1")))
    failed.push("LCR below 100%");
  if (ratioBelow(s.available_stable_funding, s.required_stable_funding, dec("1")))
    failed.push("NSFR below 100%");
  if (!floorPass) failed.push(`output floor breached: ${floorDetail}`);
  if (s.cet1_min_30d !== null && dCmp(s.cet1_min_30d, effMin) < 0)
    failed.push("30-day CET1 minimum below effective minimum " +
      "(BankProof-standard 30-day rule)");
  if (s.lcr_min_30d !== null && dCmp(s.lcr_min_30d, dec("1")) < 0)
    failed.push("30-day LCR minimum below 100% (LIQ1)");
  if (s.cet1_fair !== null && s.unrealised_loss_total !== null
      && dCmp(s.cet1_fair, dSub(s.cet1, s.unrealised_loss_total)) !== 0)
    failed.push("CET1_fair inconsistent: CET1_fair != CET1 - unrealised losses");
  if (failed.length) { reasons.push(...failed); return out("FAIL"); }

  const breached = [];
  if (ratioBelow(s.cet1, s.rwa, effMin))
    breached.push("CET1 inside the combined buffer (hard minimum <= CET1 < " +
      "effective minimum): distributions restricted (Basel RBC30.2-30.4; " +
      "buffer is not a new minimum, RBC30.3); MDA amount not computed");
  if (s.unrealised_loss_total !== null && dCmp(s.cet1, ZERO) > 0
      && dCmp(s.unrealised_loss_total, dMul(dec("0.10"), s.cet1)) > 0) {
    flags.push("MATERIAL_VALUATION_GAP");
    reasons.push("unrealised losses exceed 10% of CET1 (design parameter, not a rule)");
  }
  if (s.cet1_fair !== null && ratioBelow(s.cet1_fair, s.rwa, effMin)) {
    breached.push("CET1 at fair value below effective minimum (Invariant 10b, " +
      "dual basis, gross values): BUFFER_BREACH with MATERIAL_VALUATION_GAP " +
      "flag, never a standalone FAIL until the tax treatment of unrealised " +
      "losses is specified");
    if (!flags.includes("MATERIAL_VALUATION_GAP"))
      flags.push("MATERIAL_VALUATION_GAP");
  }
  if (breached.length) { reasons.push(...breached); return out("BUFFER_BREACH"); }

  reasons.push("all minima hold; CET1 at or above effective minimum");
  return out("PASS");
}

export const snapshotVerdict = (input) => checkSnapshotV2(input).status;
