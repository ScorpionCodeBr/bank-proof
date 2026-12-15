"""Tests for the BankProof snapshot v0.2 (Basel III, R7/R8).

Council phase 2, Counsellor 3 (Basel / regulation): buffers, Pillar 2,
standardised RWA, output floor by jurisdiction, 3-state verdict
(PASS / BUFFER_BREACH / FAIL) + INCOMPLETE, Invariant 10b dual basis,
denominator <= 0, and relative (not absolute) identity tolerance.
Exact arithmetic is Decimal throughout: no test relies on binary
float equality.

Synthetic data only; no real bank data.
"""
from decimal import Decimal

from bankproof.ratios import (
    BUFFER_BREACH,
    FAIL,
    FLOOR_SCHEDULE,
    INCOMPLETE,
    PASS,
    Snapshot,
    check_floor_declaration,
    check_output_floor,
    check_snapshot_v2,
    effective_minima,
    floor_factor_for,
    floored_rwa,
    snapshot_verdict,
)


def _v2_good(**overrides):
    """A complete, passing v0.2 snapshot (Basel-RBC90, Dec 2026)."""
    kw = dict(
        assets_total=1_000_000_000, liabilities_total=920_000_000,
        equity_total=80_000_000, cet1=62_000_000, tier1=68_000_000,
        total_capital=78_000_000, rwa=500_000_000,
        total_exposure=1_115_000_000, hqla=320_000_000,
        net_cash_outflows_30d=250_000_000,
        available_stable_funding=850_000_000,
        required_stable_funding=780_000_000,
        buffer_conservation_bps=250, ccyb_bps=0, ccyb_br_bps=0,
        sib_surcharge_bps=0, p2r_cet1_bps=0,
        p2r_source="synthetic demo: no P2R add-on declared (illustrative only)",
        rwa_standardised=500_000_000, rwa_pre_floor=480_000_000,
        floor_factor_bps=6500, floor_asof_date="2026-12-09",
        floor_scope="total", uses_internal_models=True,
        transitional_cap_applied=False, jurisdiction="Basel-RBC90",
        framework_version="Basel Framework RBC90 (2026)",
        leverage_min_bps=300, leverage_basis="consolidated",
        leverage_numerator="tier1", consolidation_scope="consolidated",
        cet1_avg_30d="0.124", cet1_min_30d="0.124",
        lcr_avg_30d="1.28", lcr_min_30d="1.28",
        unrealised_loss_total=0, cet1_fair=62_000_000,
        valuation_date="2026-12-09", valuation_basis="gross",
    )
    kw.update(overrides)
    return Snapshot(**kw)


def _br(**overrides):
    """A complete v0.2 snapshot for Brazil (72.5% flat, IRB parcel)."""
    kw = dict(
        jurisdiction="BR", floor_factor_bps=7250,
        floor_scope="irb_credit_parcel",
        framework_version="Res. BCB 303/2023",
        rwa_standardised=120_000_000,  # RWACPAD (credit-IRB parcel)
        rwa_pre_floor=100_000_000,     # parcel RWA before the floor
        rwa_irb_credit=100_000_000,    # reported post-floor parcel
    )
    kw.update(overrides)
    return _v2_good(**kw)


# --- effective minima -------------------------------------------------

def test_effective_minimum_adds_buffers():
    m = effective_minima(_v2_good())
    assert m is not None
    assert m["cet1_min_bps"] == 700  # 450 + 250 conservation + 0 + 0 + 0
    assert m["cet1_min"] == Decimal("0.07")
    assert m["cet1_hard_min_bps"] == 450  # 4.5% + P2R 0
    assert m["cet1_hard_min"] == Decimal("0.045")


def test_effective_minimum_adds_ccyb_sib_and_p2r():
    m = effective_minima(_v2_good(ccyb_bps=100, sib_surcharge_bps=100,
                                  p2r_cet1_bps=50))
    assert m["cet1_min_bps"] == 950
    assert m["cet1_min"] == Decimal("0.095")
    assert m["cet1_hard_min_bps"] == 500  # 4.5% + P2R 0.5%


def test_missing_buffer_field_is_incomplete_not_pass():
    s = _v2_good(buffer_conservation_bps=None)
    assert effective_minima(s) is None
    assert snapshot_verdict(s) == INCOMPLETE


def test_p2r_zero_without_source_is_incomplete():
    assert snapshot_verdict(_v2_good(p2r_source=None)) == INCOMPLETE


def test_good_snapshot_passes_v2():
    result = check_snapshot_v2(_v2_good())
    assert result.status == PASS
    assert result.effective_cet1_min == Decimal("0.07")
    assert result.cet1_ratio == Decimal(62_000_000) / Decimal(500_000_000)
    # Pre-floor ratio is published next to the reported ratio (KM1 4a).
    assert result.cet1_ratio_pre_floor == Decimal(62_000_000) / Decimal(480_000_000)
    assert result.floored_rwa == Decimal(480_000_000)


# --- output floor: Basel calendar --------------------------------------

def test_basel_floor_factor_2026_is_65_percent():
    assert floor_factor_for("Basel-RBC90", "2026-12-09") == 6500
    assert floor_factor_for("Basel-RBC90", "2028-01-01") == 7250
    assert floor_factor_for("Basel-RBC90", "2030-06-01") == 7250  # end state persists


def test_basel_floor_7250_in_2026_is_incomplete_not_breach():
    # Fixing 72.5% in Dec 2026 would fail banks compliant with the
    # transitional 65%: a declaration that disagrees with the schedule
    # is INCOMPLETE, with the table cited.
    s = _v2_good(floor_factor_bps=7250)
    assert snapshot_verdict(s) == INCOMPLETE
    ok, reason = check_floor_declaration(s)
    assert not ok and "6500" in reason


def test_unknown_jurisdiction_is_incomplete_never_basel_default():
    assert snapshot_verdict(_v2_good(jurisdiction="XX")) == INCOMPLETE
    assert floor_factor_for("XX", "2026-12-09") is None


def test_floor_breach_is_fail():
    # Reported RWA below floored RWA: pre-floor 480m, standardised
    # 700m at 65% -> floor 455m; floored 480m; report 470m < 480m.
    s = _v2_good(rwa_standardised=700_000_000, rwa=470_000_000)
    assert floored_rwa(s) == Decimal(480_000_000)
    assert snapshot_verdict(s) == FAIL


def test_standardised_only_bank_floor_binds_trivially():
    s = _v2_good(uses_internal_models=False)
    ok, _ = check_output_floor(s)
    assert ok is True
    assert snapshot_verdict(s) == PASS


# --- output floor: Brazil ----------------------------------------------

def test_brazil_floor_is_7250_flat_on_irb_parcel():
    assert FLOOR_SCHEDULE["BR"] == {"credit-IRB": 7250}
    assert floor_factor_for("BR", "2026-12-09") == 7250
    assert floor_factor_for("BR", "2023-03-16") == 7250  # no phase-in
    s = _br()
    assert snapshot_verdict(s) == PASS
    # Parcel floor: max(100m, 0.725 * 120m) = 100m; reported parcel 100m.
    assert floored_rwa(s) == Decimal(100_000_000)


def test_brazil_floor_wrong_factor_is_incomplete():
    assert snapshot_verdict(_br(floor_factor_bps=6500)) == INCOMPLETE


def test_brazil_floor_on_total_rwa_is_incomplete():
    # The Brazilian floor applies to the parcel, not to total RWA.
    assert snapshot_verdict(_br(floor_scope="total")) == INCOMPLETE


def test_brazil_parcel_below_floor_is_fail():
    s = _br(rwa_standardised=200_000_000, rwa_irb_credit=100_000_000)
    # floored parcel = max(100m, 0.725*200m) = 145m > reported 100m.
    assert floored_rwa(s) == Decimal(145_000_000)
    assert snapshot_verdict(s) == FAIL


def test_brazil_irb_parcel_missing_is_incomplete():
    assert snapshot_verdict(_br(rwa_irb_credit=None)) == INCOMPLETE


# --- three-state verdict -----------------------------------------------

def test_cet1_inside_buffer_is_buffer_breach_not_fail():
    # CET1 5% of RWA: above the 4.5% hard minimum, below the 7%
    # effective minimum. Presenting it as FAIL would be as dishonest
    # as the old PASS.
    s = _v2_good(cet1=25_000_000, cet1_fair=25_000_000)
    result = check_snapshot_v2(s)
    assert result.status == BUFFER_BREACH
    assert any("combined buffer" in r for r in result.reasons)
    assert "MDA" not in " ".join(result.reasons).replace("MDA amount not computed", "")


def test_cet1_below_hard_minimum_is_fail():
    s = _v2_good(cet1=20_000_000, cet1_fair=20_000_000)
    assert snapshot_verdict(s) == FAIL  # 4% < 4.5% + P2R


def test_buffer_breach_does_not_compute_mda():
    result = check_snapshot_v2(_v2_good(cet1=25_000_000, cet1_fair=25_000_000))
    assert result.status == BUFFER_BREACH
    assert not any("MDA =" in r or "maximum distributable" in r.lower()
                   for r in result.reasons)


def test_leverage_individual_basis_requires_cet1_numerator():
    # Res. CMN 5.223/2025, art. 3: individual minimum 2.25% on
    # Capital Principal (CET1), not Tier 1.
    s = _v2_good(leverage_basis="individual", leverage_numerator="tier1",
                 leverage_min_bps=225)
    assert snapshot_verdict(s) == INCOMPLETE
    s = _v2_good(leverage_basis="individual", leverage_numerator="cet1",
                 leverage_min_bps=225)
    assert snapshot_verdict(s) == PASS  # CET1/exposure 5.56% >= 2.25%


def test_30d_minimum_breach_is_fail_even_if_day_passes():
    s = _v2_good(cet1_min_30d="0.06")  # day 12.4% passes; 30d min 6% < 7%
    assert snapshot_verdict(s) == FAIL
    s = _v2_good(lcr_min_30d="0.9")
    assert snapshot_verdict(s) == FAIL


def test_30d_series_missing_is_incomplete():
    assert snapshot_verdict(_v2_good(cet1_min_30d=None)) == INCOMPLETE


# --- Invariant 10b: dual basis ------------------------------------------

def test_cet1_fair_below_effective_minimum_is_buffer_breach_not_fail():
    # Amortised CET1 12.4% passes; fair-value CET1 6% is inside the
    # buffer. Never a standalone FAIL until the tax treatment of
    # unrealised losses is specified (consensus §5, D11).
    s = _v2_good(unrealised_loss_total=32_000_000, cet1_fair=30_000_000)
    result = check_snapshot_v2(s)
    assert result.status == BUFFER_BREACH
    assert "MATERIAL_VALUATION_GAP" in result.flags


def test_cet1_fair_below_hard_minimum_is_still_not_standalone_fail():
    s = _v2_good(unrealised_loss_total=45_000_000, cet1_fair=17_000_000)
    result = check_snapshot_v2(s)
    assert result.status == BUFFER_BREACH  # 3.4% fair, 12.4% amortised


def test_cet1_fair_fails_only_if_amortised_basis_fails_too():
    s = _v2_good(cet1=20_000_000, unrealised_loss_total=5_000_000,
                 cet1_fair=15_000_000)
    assert snapshot_verdict(s) == FAIL  # amortised 4% < 4.5% hard minimum


def test_unrealised_losses_above_10pct_of_cet1_flag_even_when_passing():
    # Losses 7m on CET1 62m = 11.3% > 10%: flag, but fair CET1 11%
    # is above the 7% effective minimum, so the verdict stays PASS.
    s = _v2_good(unrealised_loss_total=7_000_000, cet1_fair=55_000_000)
    result = check_snapshot_v2(s)
    assert result.status == PASS
    assert "MATERIAL_VALUATION_GAP" in result.flags


def test_cet1_fair_inconsistent_with_losses_is_fail():
    s = _v2_good(unrealised_loss_total=10_000_000, cet1_fair=62_000_000)
    assert snapshot_verdict(s) == FAIL  # fair must equal 62m - 10m


def test_valuation_basis_undeclared_is_incomplete():
    assert snapshot_verdict(_v2_good(valuation_basis=None)) == INCOMPLETE
    assert snapshot_verdict(_v2_good(valuation_basis="net_of_deferred_tax")) == PASS


# --- denominator <= 0 and relative tolerance ----------------------------

def test_zero_rwa_is_incomplete_not_vacuously_valid():
    # A vacuous implication would pass rwa = 0; here it is
    # INCOMPLETE in both readings.
    assert snapshot_verdict(_v2_good(rwa=0)) == INCOMPLETE
    assert snapshot_verdict(_v2_good(total_exposure=0)) == INCOMPLETE
    assert snapshot_verdict(_v2_good(net_cash_outflows_30d=0)) == INCOMPLETE


def test_identity_tolerance_is_relative_not_absolute():
    # A 1-unit discrepancy on a 1e12 balance sheet is 1e-12 relative:
    # inside epsilon 1e-9, so it passes (the old absolute 0.01 failed it).
    s = _v2_good(assets_total=1_000_000_000_001,
                 liabilities_total=920_000_000_000, equity_total=80_000_000_000)
    assert snapshot_verdict(s) == PASS
    # The same 1-unit discrepancy on a 1,000-scale sheet is 1e-3
    # relative: outside epsilon, so it fails.
    small = _v2_good(assets_total=1001, liabilities_total=920,
                     equity_total=80, cet1=62, tier1=68, total_capital=78,
                     rwa=500, total_exposure=1115, hqla=320,
                     net_cash_outflows_30d=250,
                     available_stable_funding=850,
                     required_stable_funding=780,
                     rwa_standardised=500, rwa_pre_floor=480,
                     cet1_fair=62, unrealised_loss_total=0,
                     cet1_avg_30d="0.124", cet1_min_30d="0.124",
                     lcr_avg_30d="1.28", lcr_min_30d="1.28")
    assert snapshot_verdict(small) == FAIL


def test_exact_arithmetic_uses_decimal_not_float():
    s = _v2_good(cet1=1, rwa=3, cet1_fair=1, tier1=2, total_capital=3,
                 rwa_standardised=3, rwa_pre_floor=3)
    result = check_snapshot_v2(s)
    assert isinstance(result.cet1_ratio, Decimal)
    assert result.cet1_ratio == Decimal(1) / Decimal(3)
    assert result.cet1_ratio != 1 / 3  # float 1/3 is not the Decimal quotient
