"""Basel III ratio checks — pure functions over a reported snapshot.

These functions check *reported* numbers against *stated* rules.
They cannot detect lying at the data-entry door; see
docs/07-threat-model-and-limits.md.

Snapshot v0.2 (Council phase 2, Counsellor 3 — Basel / regulation;
deliberation R7/R8, consensus §2 items 6–7):

* Buffers, Pillar 2 add-on, standardised RWA and the output floor are
  mandatory *declared* fields. A missing field is INCOMPLETE, never
  silently 0.
* The output-floor factor is a declared field checked against a table
  *by jurisdiction* — never derived from the year. Brazil is 72.5%
  flat on the credit-IRB parcel (Res. BCB 303/2023, art. 34); the
  Basel calendar (RBC90.1: 65% in 2026, 72.5% only from 1 Jan 2028)
  is one jurisdiction among others, never the global default.
* The verdict has four states: PASS / BUFFER_BREACH / FAIL /
  INCOMPLETE. Falling inside the combined buffer restricts
  distributions (Basel RBC30.2–30.4; RBC30.3: the buffer is not a
  new minimum) — it is not a breach of the minimum.
* Invariant 10b (dual basis): CET1 at fair value below the effective
  minimum is BUFFER_BREACH with the MATERIAL_VALUATION_GAP flag,
  never a standalone FAIL, until the tax treatment of unrealised
  losses is specified.
* All exact arithmetic uses Decimal, never binary float: with float,
  the balance-sheet identity and the floor comparison are not exact
  (a Decimal sum of published figures is reproducible bit-for-bit;
  a float sum is not). Inputs given as float are converted through
  str() so the *published decimal* is what is checked, not the
  nearest binary approximation.
"""
from dataclasses import dataclass
from decimal import Decimal


def _dec(value) -> Decimal | None:
    """Coerce an int/float/str/Decimal amount to exact Decimal.

    Floats go through str() so 0.045 means Decimal("0.045"), not the
    binary double nearest to 0.045. None stays None (missing field).
    """
    if value is None:
        return None
    if isinstance(value, Decimal):
        return value
    if isinstance(value, bool):
        raise TypeError("boolean is not an amount")
    if isinstance(value, int):
        return Decimal(value)
    if isinstance(value, float):
        return Decimal(str(value))
    if isinstance(value, str):
        return Decimal(value)
    raise TypeError(f"not an amount: {value!r}")


# Output-floor factor, in basis points, by jurisdiction and rule.
# Basel: RBC90.1 phase-in (50% 2023 ... 72.5% from 1 Jan 2028; the
# end state persists after the last tabulated year).
# Brazil: Res. BCB 303/2023, art. 34 — 72.5% FLAT on the credit-IRB
# parcel (RWACIRB = max{internal-model RWA; 0.725 x RWACPAD} +
# RWACPAD(Parcial)); there is NO Brazilian 50->72.5% phase-in, and
# the floor applies to the parcel, not to total RWA (floorScope
# "irb_credit_parcel"). The factor is a DECLARED snapshot field;
# this table is only the reference the verifier checks the
# declaration against. A jurisdiction not in this table is
# INCOMPLETE, never defaulted to Basel.
FLOOR_SCHEDULE = {
    "Basel-RBC90": {2023: 5000, 2024: 5500, 2025: 6000,
                    2026: 6500, 2027: 7000, 2028: 7250},
    "BR": {"credit-IRB": 7250},  # flat; Res. BCB 303/2023, art. 34
    "EU-CRR3": {2025: 5000, 2026: 5500, 2027: 6000,
                2028: 6500, 2029: 7000, 2030: 7250},
    "UK-PRA": {2027: 6000, 2028: 6500, 2029: 7000, 2030: 7250},
}

# Brazilian leverage phase-in, Res. CMN 5.223/2025.
# Consolidated basis (art. 2, para. 1): 2% Jul–Dec 2026, 2.5% 2027,
# 3% from Jan 2028. Does NOT apply to the banks in art. 2, para. 2
# (multiplos, comerciais, investimento, desenvolvimento, BNDES,
# bancos de cambio, caixas economicas, cooperativas de credito).
# Individual basis (art. 3, on Capital Principal — CET1 — material
# S2 conglomerates only): 0.75% / 1.5% / 2.25% on the same dates.
# Keys are (year, month) from which the value applies.
LEVERAGE_SCHEDULE_BR_CONSOLIDATED = {
    (2026, 7): 200, (2027, 1): 250, (2028, 1): 300,
}
LEVERAGE_SCHEDULE_BR_INDIVIDUAL = {
    (2026, 7): 75, (2027, 1): 150, (2028, 1): 225,
}

# Pillar 1 minima (Basel RBC20; Brazil: Res. CMN 4.958/2021).
CET1_MIN_BPS = 450
TIER1_MIN = Decimal("0.06")
TOTAL_CAPITAL_MIN = Decimal("0.08")
LCR_MIN = Decimal("1")
NSFR_MIN = Decimal("1")

# Invariant 10b: unrealised losses above this share of CET1 flag
# MATERIAL_VALUATION_GAP. Published design parameter, not a rule.
VALUATION_GAP_THRESHOLD = Decimal("0.10")

# Verdict states.
PASS = "PASS"
BUFFER_BREACH = "BUFFER_BREACH"
FAIL = "FAIL"
INCOMPLETE = "INCOMPLETE"


@dataclass(frozen=True)
class Snapshot:
    """One reported balance-sheet snapshot. All amounts in one currency.

    Amounts and ratios are stored as exact Decimal (see _dec).
    The v0.2 fields are mandatory declared requirements: None means
    INCOMPLETE, never an implicit 0. Legacy bare-minimum fields
    (cet1_min etc.) are retained only for the legacy check_snapshot /
    verdict(list) path; the canonical verdict is snapshot_verdict(),
    which uses the effective minimum below.
    """
    assets_total: Decimal
    liabilities_total: Decimal
    equity_total: Decimal
    cet1: Decimal
    tier1: Decimal
    total_capital: Decimal
    rwa: Decimal                    # RWA as reported (post-floor)
    total_exposure: Decimal
    hqla: Decimal
    net_cash_outflows_30d: Decimal
    available_stable_funding: Decimal
    required_stable_funding: Decimal
    # Legacy bare Pillar 1 minima (kept for check_snapshot only).
    cet1_min: Decimal = Decimal("0.045")          # 4.5% (bare minimum)
    tier1_min: Decimal = Decimal("0.06")          # 6%
    total_capital_min: Decimal = Decimal("0.08")  # 8%
    leverage_min: Decimal = Decimal("0.03")       # 3%
    lcr_min: Decimal = Decimal("1")               # 100%
    nsfr_min: Decimal = Decimal("1")              # 100%
    # --- v0.2: mandatory declared requirements (None = INCOMPLETE) ---
    buffer_conservation_bps: int | None = None   # 250 (Res. CMN 4.958/2021)
    ccyb_bps: int | None = None      # institution-weighted CCyB; BR leg 0
    ccyb_br_bps: int | None = None   # ACCPBrasil, Circular 3.769/2015 art. 3
    sib_surcharge_bps: int | None = None  # D-SIB / ACP sistemico; S1 only
    p2r_cet1_bps: int | None = None  # Pillar 2 add-on, as declared by bank
    p2r_source: str | None = None    # e.g. "BCB SREP letter 2026-03-14"
    rwa_standardised: Decimal | None = None
    rwa_pre_floor: Decimal | None = None
    rwa_irb_credit: Decimal | None = None  # reported post-floor IRB parcel (BR)
    floor_factor_bps: int | None = None
    floor_asof_date: str | None = None       # ISO date, e.g. "2026-12-09"
    floor_scope: str | None = None  # "total" | "irb_credit_parcel"
    uses_internal_models: bool | None = None
    transitional_cap_applied: bool | None = None  # RBC90.2 25% cap, if any
    jurisdiction: str | None = None          # e.g. "BR", "Basel-RBC90"
    framework_version: str | None = None     # e.g. "Res. BCB 303/2023"
    leverage_min_bps: int | None = None
    leverage_basis: str | None = None  # "consolidated"|"individual"|"subconsolidated"
    leverage_numerator: str | None = None  # "tier1" | "cet1" (individual BR)
    consolidation_scope: str | None = None  # "consolidated"|"subconsolidated"|"individual"
    epsilon: Decimal = Decimal("1e-9")  # RELATIVE identity tolerance (see N2)
    # --- v0.2: anti-window-dressing, 30-day series ---
    # Ratios (not amounts). The 30-day CET1 average/minimum is a
    # BankProof-standard rule, not a Basel requirement; the 30-day
    # LCR average follows Basel LIQ1 (daily observations).
    cet1_avg_30d: Decimal | None = None
    cet1_min_30d: Decimal | None = None
    lcr_avg_30d: Decimal | None = None
    lcr_min_30d: Decimal | None = None
    # --- Invariant 10b: dual basis (gross values; see docs/02 §2.5) ---
    unrealised_loss_total: Decimal | None = None
    cet1_fair: Decimal | None = None
    valuation_date: str | None = None
    valuation_basis: str | None = None  # "gross" | "net_of_deferred_tax"

    def __post_init__(self):
        for name in ("assets_total", "liabilities_total", "equity_total",
                     "cet1", "tier1", "total_capital", "rwa",
                     "total_exposure", "hqla", "net_cash_outflows_30d",
                     "available_stable_funding", "required_stable_funding",
                     "cet1_min", "tier1_min", "total_capital_min",
                     "leverage_min", "lcr_min", "nsfr_min", "epsilon"):
            object.__setattr__(self, name, _dec(getattr(self, name)))
        for name in ("rwa_standardised", "rwa_pre_floor", "rwa_irb_credit",
                     "cet1_avg_30d", "cet1_min_30d", "lcr_avg_30d",
                     "lcr_min_30d", "unrealised_loss_total", "cet1_fair"):
            object.__setattr__(self, name, _dec(getattr(self, name)))


@dataclass(frozen=True)
class Check:
    name: str
    value: Decimal | None
    minimum: Decimal
    passed: bool
    detail: str


@dataclass(frozen=True)
class SnapshotCheck:
    """Full v0.2 outcome: verdict, per-check results, reasons/flags."""
    status: str  # PASS | BUFFER_BREACH | FAIL | INCOMPLETE
    checks: tuple
    reasons: tuple
    flags: tuple
    effective_cet1_min: Decimal | None
    cet1_ratio: Decimal | None
    cet1_ratio_pre_floor: Decimal | None
    cet1_fair_ratio: Decimal | None
    floored_rwa: Decimal | None


def _ratio(numerator: Decimal, denominator: Decimal) -> Decimal | None:
    if denominator <= 0:
        return None
    return numerator / denominator


def _missing_fields(s: Snapshot) -> list[str]:
    """Mandatory v0.2 declared fields that are None (INCOMPLETE)."""
    required = [
        "buffer_conservation_bps", "ccyb_bps", "ccyb_br_bps",
        "sib_surcharge_bps", "p2r_cet1_bps", "rwa_standardised",
        "rwa_pre_floor", "floor_factor_bps", "floor_asof_date",
        "floor_scope", "uses_internal_models", "transitional_cap_applied",
        "jurisdiction", "framework_version", "leverage_min_bps",
        "leverage_basis", "leverage_numerator", "consolidation_scope",
        "cet1_avg_30d", "cet1_min_30d", "lcr_avg_30d", "lcr_min_30d",
        "unrealised_loss_total", "cet1_fair", "valuation_date",
        "valuation_basis",
    ]
    missing = [f for f in required if getattr(s, f) is None]
    if s.p2r_cet1_bps is not None and not s.p2r_source:
        # A Pillar 2 add-on declared (including 0) without a source is
        # not a declaration: P2R is declared, never inferred (R7).
        missing.append("p2r_source")
    if (s.jurisdiction == "BR" and s.floor_scope == "irb_credit_parcel"
            and s.uses_internal_models and s.rwa_irb_credit is None):
        missing.append("rwa_irb_credit")
    return missing


def effective_minima(s: Snapshot) -> dict | None:
    """Effective CET1 minimum = 4.5% + conservation + CCyB + SIB + P2R.

    Returns None if any required buffer field is missing (INCOMPLETE).
    All inputs are basis points of RWA; the 4.5% Pillar 1 minimum is
    Basel RBC20 / Res. CMN 4.958/2021. Buffers sit ABOVE the minimum
    (RBC30): breaching them restricts distributions, it is not a
    breach of the minimum itself — see snapshot_verdict().
    Also returns the hard minimum (4.5% + P2R), below which the
    snapshot FAILs rather than merely breaching the buffer.
    """
    fields = [s.buffer_conservation_bps, s.ccyb_bps,
              s.sib_surcharge_bps, s.p2r_cet1_bps]
    if any(v is None for v in fields):
        return None
    bps = CET1_MIN_BPS + sum(fields)  # type: ignore[arg-type]
    hard_bps = CET1_MIN_BPS + s.p2r_cet1_bps  # type: ignore[operator]
    return {"cet1_min_bps": bps,
            "cet1_min": Decimal(bps) / Decimal(10000),
            "cet1_hard_min_bps": hard_bps,
            "cet1_hard_min": Decimal(hard_bps) / Decimal(10000),
            "tier1_min": TIER1_MIN,
            "total_capital_min": TOTAL_CAPITAL_MIN}


def floor_factor_for(jurisdiction: str, asof_date: str | None) -> int | None:
    """Scheduled floor factor (bps) for (jurisdiction, date), or None.

    Brazil ("BR") is 7250 flat on the credit-IRB parcel, independent
    of the date. Year-based schedules return the factor for the year
    of asof_date; after the last tabulated year the end state (7250)
    persists; before the first tabulated year (or with no date) the
    schedule is silent and None is returned.
    """
    table = FLOOR_SCHEDULE.get(jurisdiction)
    if table is None:
        return None
    if "credit-IRB" in table:
        return table["credit-IRB"]
    if not asof_date:
        return None
    try:
        year = int(asof_date[:4])
    except (ValueError, TypeError):
        return None
    if year in table:
        return table[year]
    years = sorted(table)
    if year > years[-1]:
        return table[years[-1]]
    return None


def check_floor_declaration(s: Snapshot) -> tuple[bool, str]:
    """Does the declared floor factor match the table for (jurisdiction, date)?

    Mismatch, unknown jurisdiction, wrong scope for the jurisdiction,
    or a missing date for a year-based schedule is INCOMPLETE — the
    table is cited in the reason. The Brazilian floor applies to the
    credit-IRB parcel (scope "irb_credit_parcel"); Basel/EU/UK apply
    to total RWA (scope "total").
    """
    if s.jurisdiction is None or s.jurisdiction not in FLOOR_SCHEDULE:
        return False, (f"jurisdiction {s.jurisdiction!r} not in FLOOR_SCHEDULE "
                       "(unknown jurisdiction is INCOMPLETE, never defaulted to Basel)")
    if s.floor_scope not in ("total", "irb_credit_parcel"):
        return False, f"floor_scope {s.floor_scope!r} must be 'total' or 'irb_credit_parcel'"
    if s.jurisdiction == "BR" and s.floor_scope != "irb_credit_parcel":
        return False, ("Brazilian floor applies to the credit-IRB parcel "
                       "(Res. BCB 303/2023, art. 34), not to total RWA")
    if s.jurisdiction != "BR" and s.floor_scope != "total":
        return False, (f"floor for {s.jurisdiction} applies to total RWA "
                       "(Basel RBC20/RBC90), not to a parcel")
    expected = floor_factor_for(s.jurisdiction, s.floor_asof_date)
    if expected is None:
        return False, (f"no scheduled floor factor for {s.jurisdiction} "
                       f"at {s.floor_asof_date} (FLOOR_SCHEDULE)")
    if s.floor_factor_bps != expected:
        return False, (f"declared floor factor {s.floor_factor_bps} bps disagrees "
                       f"with FLOOR_SCHEDULE for {s.jurisdiction} at "
                       f"{s.floor_asof_date}: {expected} bps")
    return True, (f"declared floor factor {s.floor_factor_bps} bps matches "
                  f"FLOOR_SCHEDULE for {s.jurisdiction} at {s.floor_asof_date}")


def floored_rwa(s: Snapshot) -> Decimal | None:
    """RWA after the output floor, or None if inputs are missing.

    floor = factor x RWA_standardised; floored = max(pre-floor, floor).
    For floor_scope "total", rwa_pre_floor / rwa_standardised are
    total-RWA figures. For scope "irb_credit_parcel" (Brazil), they
    denote the credit-IRB parcel: rwa_pre_floor is the parcel RWA
    before the floor and rwa_standardised is RWACPAD — the returned
    value is the floored *parcel*, not total RWA.
    For a standardised-only bank (uses_internal_models is False),
    RWA_standardised == RWA and the floor binds trivially — the
    check still runs and still publishes both numbers.
    """
    if (s.rwa_pre_floor is None or s.rwa_standardised is None
            or s.floor_factor_bps is None):
        return None
    floor = Decimal(s.floor_factor_bps) / Decimal(10000) * s.rwa_standardised
    return max(s.rwa_pre_floor, floor)


def check_output_floor(s: Snapshot) -> tuple[bool | None, str]:
    """(True, ...) if reported RWA >= floored RWA; None if INCOMPLETE.

    The declaration is validated first (check_floor_declaration): a
    factor that disagrees with the schedule is INCOMPLETE, not a
    floor breach. For the Brazilian parcel scope the reported parcel
    (rwa_irb_credit) is compared with the floored parcel.
    """
    ok, reason = check_floor_declaration(s)
    if not ok:
        return None, reason + " (INCOMPLETE)"
    if s.uses_internal_models is None:
        return None, "uses_internal_models not declared (INCOMPLETE)"
    if not s.uses_internal_models:
        return True, "standardised-only bank; output floor binds trivially"
    floored = floored_rwa(s)
    if floored is None:
        return None, "missing floor inputs (INCOMPLETE)"
    if s.floor_scope == "irb_credit_parcel":
        if s.rwa_irb_credit is None:
            return None, "reported IRB credit parcel (rwa_irb_credit) missing (INCOMPLETE)"
        if s.rwa_irb_credit < floored:
            return False, (f"reported IRB credit parcel {s.rwa_irb_credit} below "
                           f"floored parcel {floored} (factor {s.floor_factor_bps} bps)")
        return True, "reported IRB credit parcel at or above floored parcel"
    if s.rwa < floored:
        return False, (f"reported RWA {s.rwa} below floored RWA "
                       f"{floored} (factor {s.floor_factor_bps} bps)")
    return True, "reported RWA at or above floored RWA"


def check_snapshot(s: Snapshot) -> list[Check]:
    """Check invariants 1-7 from docs/02-formal-model.md (legacy path).

    Kept for backward compatibility: it checks the *bare* Pillar 1
    minima in the legacy cet1_min/tier1_min/... fields and returns a
    binary verdict via verdict(). The canonical v0.2 check is
    check_snapshot_v2(), which uses the effective minimum, the
    output floor and the 3-state verdict. The balance-sheet identity
    uses the snapshot's published RELATIVE tolerance epsilon: the
    allowed discrepancy is epsilon * max(|A|, |L+E|), not a fixed
    absolute 0.01 (foundations N2 — an absolute tolerance has no
    scale for a bank balance sheet).
    """
    checks: list[Check] = []
    scale = max(abs(s.assets_total), abs(s.liabilities_total + s.equity_total))
    tolerance = s.epsilon * scale
    diff = s.assets_total - (s.liabilities_total + s.equity_total)
    identity_ok = abs(diff) <= tolerance
    checks.append(Check("balance-sheet identity  A = L + E",
                         diff, Decimal("0"), identity_ok,
                         f"|A-(L+E)|={abs(diff)} <= epsilon*scale={tolerance} "
                         f"(epsilon={s.epsilon} relative)"))
    leverage_num = s.tier1 if s.leverage_numerator in (None, "tier1") else s.cet1
    for name, num, den, minimum in [
        ("CET1 / RWA", s.cet1, s.rwa, s.cet1_min),
        ("Tier 1 / RWA", s.tier1, s.rwa, s.tier1_min),
        ("Total capital / RWA", s.total_capital, s.rwa, s.total_capital_min),
        ("Leverage  numerator / exposure", leverage_num, s.total_exposure, s.leverage_min),
        ("LCR  HQLA / outflows (30d)", s.hqla, s.net_cash_outflows_30d, s.lcr_min),
        ("NSFR  ASF / RSF", s.available_stable_funding, s.required_stable_funding, s.nsfr_min),
    ]:
        value = _ratio(num, den)
        passed = value is not None and value >= minimum
        checks.append(Check(name, value, minimum, passed,
                            f"{value:.2%}" if value is not None else "undefined (denominator <= 0)"))
    return checks


def check_snapshot_v2(s: Snapshot) -> SnapshotCheck:
    """Full snapshot v0.2 check: PASS / BUFFER_BREACH / FAIL / INCOMPLETE.

    - INCOMPLETE: any mandatory declared field is None, any ratio
      denominator is <= 0, the floor declaration disagrees with the
      schedule for (jurisdiction, date), the leverage basis/numerator
      pair is inconsistent, or the valuation basis is undeclared.
    - FAIL: any Pillar 1 minimum breached (CET1 < 4.5% + P2R, Tier 1
      < 6%, total < 8%, leverage < minimum, LCR < 100%, NSFR < 100%),
      or identity broken, or floor breached, or 30-day minimum
      breached, or CET1_fair inconsistent with CET1 minus losses.
    - BUFFER_BREACH: all minima hold, but CET1 is inside the combined
      buffer (4.5% + P2R <= CET1 < effective minimum), or CET1_fair
      is below the effective minimum. The bank keeps operating;
      distributions are restricted (Basel RBC30.2–30.4; the buffer
      is NOT a new minimum, RBC30.3). BUFFER_BREACH never computes
      an MDA amount — that needs profits and a distribution plan,
      which are outside the snapshot.
    - PASS: everything above holds and CET1 (both bases) is at or
      above the effective minimum.
    CET1_fair below the effective minimum is BUFFER_BREACH with the
    MATERIAL_VALUATION_GAP flag (when losses exceed 10% of CET1),
    never a standalone FAIL — the tax treatment of unrealised losses
    is unspecified (consensus §5, D11).
    """
    reasons: list[str] = []
    flags: list[str] = []
    minima = effective_minima(s)
    floored = floored_rwa(s)
    cet1_ratio = _ratio(s.cet1, s.rwa)
    cet1_pre = _ratio(s.cet1, s.rwa_pre_floor) if s.rwa_pre_floor else None
    cet1_fair_ratio = _ratio(s.cet1_fair, s.rwa) if s.cet1_fair is not None else None

    checks: list[Check] = []
    scale = max(abs(s.assets_total), abs(s.liabilities_total + s.equity_total))
    tolerance = s.epsilon * scale
    diff = s.assets_total - (s.liabilities_total + s.equity_total)
    identity_ok = abs(diff) <= tolerance
    checks.append(Check("balance-sheet identity  A = L + E", diff,
                        Decimal("0"), identity_ok,
                        f"|A-(L+E)|={abs(diff)} <= epsilon*scale={tolerance}"))
    eff_min = minima["cet1_min"] if minima else None
    hard_min = minima["cet1_hard_min"] if minima else None
    leverage_num = s.cet1 if s.leverage_numerator == "cet1" else s.tier1
    lev_min = (Decimal(s.leverage_min_bps) / Decimal(10000)
               if s.leverage_min_bps is not None else s.leverage_min)
    for name, num, den, minimum in [
        ("CET1 / RWA", s.cet1, s.rwa, eff_min if eff_min is not None else s.cet1_min),
        ("Tier 1 / RWA", s.tier1, s.rwa, TIER1_MIN),
        ("Total capital / RWA", s.total_capital, s.rwa, TOTAL_CAPITAL_MIN),
        ("Leverage  numerator / exposure", leverage_num, s.total_exposure, lev_min),
        ("LCR  HQLA / outflows (30d)", s.hqla, s.net_cash_outflows_30d, LCR_MIN),
        ("NSFR  ASF / RSF", s.available_stable_funding, s.required_stable_funding, NSFR_MIN),
    ]:
        value = _ratio(num, den)
        passed = value is not None and value >= minimum
        checks.append(Check(name, value, minimum, passed,
                            f"{value:.2%}" if value is not None else "undefined (denominator <= 0)"))
    if s.cet1_fair is not None:
        checks.append(Check("CET1 (fair value) / RWA", cet1_fair_ratio,
                            eff_min if eff_min is not None else s.cet1_min,
                            cet1_fair_ratio is not None and eff_min is not None
                            and cet1_fair_ratio >= eff_min,
                            "dual basis, Invariant 10b (gross values)"))

    # --- INCOMPLETE gates (checked first; a missing declaration is
    # not a pass and not a fail) ---
    incomplete: list[str] = []
    missing = _missing_fields(s)
    if missing:
        incomplete.append(f"missing mandatory declared fields: {', '.join(missing)}")
    for name, den in [("RWA", s.rwa), ("total exposure", s.total_exposure),
                      ("net cash outflows (30d)", s.net_cash_outflows_30d),
                      ("required stable funding", s.required_stable_funding)]:
        if den <= 0:
            incomplete.append(f"denominator <= 0: {name} = {den}")
    if s.rwa_pre_floor is not None and s.rwa_pre_floor <= 0:
        incomplete.append(f"denominator <= 0: rwa_pre_floor = {s.rwa_pre_floor}")
    if s.rwa_standardised is not None and s.rwa_standardised <= 0:
        incomplete.append(f"denominator <= 0: rwa_standardised = {s.rwa_standardised}")
    floor_ok, floor_reason = check_floor_declaration(s)
    if not floor_ok:
        incomplete.append(f"floor declaration: {floor_reason}")
    if s.leverage_basis == "individual" and s.leverage_numerator != "cet1":
        incomplete.append("leverage basis 'individual' (BR, Res. CMN 5.223/2025 "
                          "art. 3) requires numerator 'cet1' (Capital Principal), "
                          f"not {s.leverage_numerator!r}")
    if s.leverage_basis in ("consolidated", "subconsolidated") \
            and s.leverage_numerator not in (None, "tier1"):
        incomplete.append(f"leverage basis {s.leverage_basis!r} requires numerator "
                          f"'tier1', not {s.leverage_numerator!r}")
    if s.valuation_basis not in (None, "gross", "net_of_deferred_tax"):
        incomplete.append(f"valuation_basis {s.valuation_basis!r} must be "
                          "'gross' or 'net_of_deferred_tax'")
    if incomplete:
        reasons.extend(incomplete)
        return SnapshotCheck(INCOMPLETE, tuple(checks), tuple(reasons),
                             tuple(flags), eff_min, cet1_ratio, cet1_pre,
                             cet1_fair_ratio, floored)

    assert minima is not None and eff_min is not None and hard_min is not None
    floor_pass, floor_detail = check_output_floor(s)
    if floor_pass is None:
        return SnapshotCheck(INCOMPLETE, tuple(checks),
                             tuple(reasons + [f"output floor: {floor_detail}"]),
                             tuple(flags), eff_min, cet1_ratio, cet1_pre,
                             cet1_fair_ratio, floored)

    # --- FAIL gates ---
    failed: list[str] = []
    if not identity_ok:
        failed.append(f"balance-sheet identity broken: |A-(L+E)|={abs(diff)} "
                      f"> epsilon*scale={tolerance}")
    if cet1_ratio is not None and cet1_ratio < hard_min:
        failed.append(f"CET1 {cet1_ratio:.2%} below hard minimum "
                      f"(4.5% + P2R) {hard_min:.2%}")
    if s.tier1 is not None and _ratio(s.tier1, s.rwa) < TIER1_MIN:
        failed.append(f"Tier 1 {_ratio(s.tier1, s.rwa):.2%} below 6%")
    if _ratio(s.total_capital, s.rwa) < TOTAL_CAPITAL_MIN:
        failed.append(f"Total capital {_ratio(s.total_capital, s.rwa):.2%} below 8%")
    lev_ratio = _ratio(leverage_num, s.total_exposure)
    if lev_ratio is not None and lev_ratio < lev_min:
        failed.append(f"Leverage {lev_ratio:.2%} below minimum {lev_min:.2%} "
                      f"(basis {s.leverage_basis}, numerator {s.leverage_numerator})")
    if _ratio(s.hqla, s.net_cash_outflows_30d) < LCR_MIN:
        failed.append("LCR below 100%")
    if _ratio(s.available_stable_funding, s.required_stable_funding) < NSFR_MIN:
        failed.append("NSFR below 100%")
    if not floor_pass:
        failed.append(f"output floor breached: {floor_detail}")
    if s.cet1_min_30d is not None and s.cet1_min_30d < eff_min:
        failed.append(f"30-day CET1 minimum {s.cet1_min_30d:.2%} below effective "
                      f"minimum {eff_min:.2%} (BankProof-standard 30-day rule)")
    if s.lcr_min_30d is not None and s.lcr_min_30d < LCR_MIN:
        failed.append(f"30-day LCR minimum {s.lcr_min_30d:.2%} below 100% (LIQ1)")
    if (s.cet1_fair is not None and s.unrealised_loss_total is not None
            and s.cet1_fair != s.cet1 - s.unrealised_loss_total):
        failed.append("CET1_fair inconsistent: CET1_fair != CET1 - unrealised losses "
                      f"({s.cet1_fair} != {s.cet1 - s.unrealised_loss_total})")
    if failed:
        reasons.extend(failed)
        return SnapshotCheck(FAIL, tuple(checks), tuple(reasons),
                             tuple(flags), eff_min, cet1_ratio, cet1_pre,
                             cet1_fair_ratio, floored)

    # --- BUFFER_BREACH gates (minima hold; buffer or fair value inside) ---
    breached: list[str] = []
    if cet1_ratio is not None and cet1_ratio < eff_min:
        breached.append(f"CET1 {cet1_ratio:.2%} inside the combined buffer "
                        f"(hard minimum {hard_min:.2%} <= CET1 < effective "
                        f"minimum {eff_min:.2%}): distributions restricted "
                        "(Basel RBC30.2-30.4; buffer is not a new minimum, "
                        "RBC30.3); MDA amount not computed")
    if (s.unrealised_loss_total is not None and s.cet1 > 0
            and s.unrealised_loss_total > VALUATION_GAP_THRESHOLD * s.cet1):
        flags.append("MATERIAL_VALUATION_GAP")
        reasons.append(f"unrealised losses {s.unrealised_loss_total} exceed 10% "
                       f"of CET1 {s.cet1} (design parameter, not a rule)")
    if cet1_fair_ratio is not None and cet1_fair_ratio < eff_min:
        breached.append(f"CET1 at fair value {cet1_fair_ratio:.2%} below effective "
                        f"minimum {eff_min:.2%} (Invariant 10b, dual basis, gross "
                        "values): BUFFER_BREACH with MATERIAL_VALUATION_GAP flag, "
                        "never a standalone FAIL until the tax treatment of "
                        "unrealised losses is specified")
        if "MATERIAL_VALUATION_GAP" not in flags:
            flags.append("MATERIAL_VALUATION_GAP")
    if breached:
        reasons.extend(breached)
        return SnapshotCheck(BUFFER_BREACH, tuple(checks), tuple(reasons),
                             tuple(flags), eff_min, cet1_ratio, cet1_pre,
                             cet1_fair_ratio, floored)

    reasons.append(f"all minima hold; CET1 {cet1_ratio:.2%} at or above effective "
                   f"minimum {eff_min:.2%}")
    return SnapshotCheck(PASS, tuple(checks), tuple(reasons), tuple(flags),
                         eff_min, cet1_ratio, cet1_pre, cet1_fair_ratio, floored)


def snapshot_verdict(s: Snapshot) -> str:
    """Canonical v0.2 verdict: PASS / BUFFER_BREACH / FAIL / INCOMPLETE."""
    return check_snapshot_v2(s).status


def verdict(checks, snapshot=None) -> str:
    """Verdict for a list of legacy checks (binary, backward compatible).

    With no snapshot, this is the legacy Invariants 1–7 verdict:
    "PASS" if all checks passed, else "FAIL". Pass a Snapshot as the
    second argument to get the canonical v0.2 verdict
    (PASS / BUFFER_BREACH / FAIL / INCOMPLETE) for that snapshot.
    """
    if snapshot is not None:
        return snapshot_verdict(snapshot)
    return "PASS" if all(c.passed for c in checks) else "FAIL"
