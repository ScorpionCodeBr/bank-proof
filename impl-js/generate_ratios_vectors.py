"""Generate ratios cross-implementation vectors (Python reference).

Run from the repo root:
    PYTHONPATH=src python3 impl-js/generate_ratios_vectors.py
Writes impl-js/ratios-crosscheck.json. The JavaScript test
(impl-js/test.mjs) runs checkSnapshotV2() from impl-js/ratios.mjs on
every case and must reproduce the Python status, flags, effective /
hard CET1 minima (bps), floored RWA and every per-check pass/fail;
disagreement between the two implementations is a bug, publicly.
Amounts are carried as decimal strings so the JS side parses the
published decimal exactly (no binary float). Synthetic data only;
the "bank" below does not exist.
"""
import json
from decimal import Decimal
from pathlib import Path

from bankproof.ratios import Snapshot, check_snapshot_v2


def base(**overrides):
    """Complete, passing v0.2 snapshot (Basel-RBC90, Dec 2026).

    Same synthetic figures as tests/test_ratios.py _v2_good().
    """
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
    return kw


def br(**overrides):
    kw = dict(
        jurisdiction="BR", floor_factor_bps=7250,
        floor_scope="irb_credit_parcel",
        framework_version="Res. BCB 303/2023",
        rwa_standardised=120_000_000,  # RWACPAD (credit-IRB parcel)
        rwa_pre_floor=100_000_000,     # parcel RWA before the floor
        rwa_irb_credit=100_000_000,    # reported post-floor parcel
    )
    kw.update(overrides)
    return base(**kw)


CASES = [
    ("good-basel-pass", base()),
    ("good-br-pass", br()),
    ("buffers-ccyb-sib-p2r-pass", base(
        ccyb_bps=100, sib_surcharge_bps=100, p2r_cet1_bps=50,
        p2r_source="synthetic SREP letter (illustrative only)")),
    # CET1 6% : above hard minimum 4.5%, inside the 7% buffer.
    ("buffer-breach-cet1", base(
        cet1=30_000_000, cet1_fair=30_000_000, cet1_min_30d="0.07")),
    # Fair-value CET1 6.4% < 7% with losses > 10% of CET1: 10b.
    ("buffer-breach-fair-value", base(
        unrealised_loss_total=30_000_000, cet1_fair=32_000_000)),
    # Losses > 10% of CET1 but fair ratio still >= effective: PASS + flag.
    ("pass-with-valuation-gap-flag", base(
        unrealised_loss_total=7_000_000, cet1_fair=55_000_000)),
    ("fail-cet1-below-hard-minimum", base(
        cet1=20_000_000, cet1_fair=20_000_000, cet1_min_30d="0.07")),
    ("fail-identity-broken", base(assets_total=1_001_000_000)),
    ("fail-lcr", base(hqla=200_000_000)),
    ("fail-nsfr", base(available_stable_funding=700_000_000)),
    ("fail-leverage", base(total_exposure=3_000_000_000)),
    ("fail-total-capital", base(total_capital=35_000_000)),
    # Reported RWA below floored RWA (480M): floor breached.
    ("fail-output-floor-total", base(rwa=300_000_000)),
    # BR parcel: floored = max(80M, 72.5% x 120M = 87M); reported 80M.
    ("fail-output-floor-br-parcel", br(
        rwa_pre_floor=80_000_000, rwa_irb_credit=80_000_000)),
    ("fail-30d-cet1-minimum", base(cet1_min_30d="0.06")),
    ("fail-30d-lcr-minimum", base(lcr_min_30d="0.99")),
    ("fail-cet1-fair-inconsistent", base(
        unrealised_loss_total=1_000_000, cet1_fair=60_000_000)),
    ("incomplete-missing-buffer", base(buffer_conservation_bps=None)),
    ("incomplete-p2r-without-source", base(p2r_source=None)),
    ("incomplete-floor-factor-mismatch", base(floor_factor_bps=7250)),
    ("incomplete-unknown-jurisdiction", base(jurisdiction="XX")),
    ("incomplete-br-wrong-scope", br(floor_scope="total")),
    ("incomplete-denominator-zero", base(rwa=0)),
    ("incomplete-leverage-individual-tier1", base(
        leverage_basis="individual")),
    ("incomplete-valuation-basis", base(valuation_basis="whatever")),
    ("incomplete-br-missing-parcel", br(rwa_irb_credit=None)),
    # Standardised-only BR bank: floor binds trivially, parcel absent.
    ("pass-br-standardised-only", br(
        uses_internal_models=False, rwa_irb_credit=None)),
    # Leverage individual basis (BR): CET1 numerator, 0.75% minimum.
    ("pass-leverage-individual-cet1", base(
        leverage_basis="individual", leverage_numerator="cet1",
        leverage_min_bps=75)),
    # Exact boundary: CET1 = 7.000...% of RWA in decimal strings.
    # 333,333,333 x 0.07 = 23,333,333.31 exactly; binary float would
    # be at the mercy of rounding here, exact decimal is not.
    ("pass-exact-boundary-decimal", base(
        rwa="333333333", cet1="23333333.31", cet1_fair="23333333.31",
        rwa_pre_floor=300_000_000, rwa_standardised=400_000_000,
        cet1_min_30d="0.07")),
    # One cent below the same boundary: inside the buffer.
    ("buffer-breach-one-cent-below-boundary", base(
        rwa="333333333", cet1="23333333.30", cet1_fair="23333333.30",
        rwa_pre_floor=300_000_000, rwa_standardised=400_000_000,
        cet1_min_30d="0.07")),
]



def main():
    out_cases = []
    for name, kw in CASES:
        snap = Snapshot(**kw)
        result = check_snapshot_v2(snap)
        # Emit the snapshot as the JS side consumes it: every Decimal
        # field as a normalized decimal string, the rest verbatim.
        emitted = {}
        for key, value in vars(snap).items():
            if isinstance(value, Decimal):
                emitted[key] = format(value.normalize(), "f")
            else:
                emitted[key] = value
        # Legacy minima/epsilon ride along as strings; JS defaults
        # match, but explicit is better for a cross-check vector.
        minima_bps = None
        hard_bps = None
        if result.effective_cet1_min is not None:
            minima_bps = int(result.effective_cet1_min * 10000)
        if snap.p2r_cet1_bps is not None and result.effective_cet1_min is not None:
            hard_bps = 450 + snap.p2r_cet1_bps
        out_cases.append({
            "name": name,
            "snapshot": emitted,
            "expected_status": result.status,
            "expected_flags": list(result.flags),
            "expected_effective_cet1_min_bps": minima_bps,
            "expected_cet1_hard_min_bps": hard_bps,
            "expected_floored_rwa": (
                format(result.floored_rwa.normalize(), "f")
                if result.floored_rwa is not None else None),
            "expected_checks": [
                {"name": c.name, "passed": c.passed} for c in result.checks],
        })
    out = {
        "note": "Generated by impl-js/generate_ratios_vectors.py from "
                "the Python reference implementation. Synthetic data only.",
        "cases": out_cases,
    }
    path = Path(__file__).resolve().parent / "ratios-crosscheck.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    statuses = {}
    for c in out_cases:
        statuses[c["expected_status"]] = statuses.get(c["expected_status"], 0) + 1
    print(f"wrote {path} ({len(out_cases)} cases, statuses {statuses})")


if __name__ == "__main__":
    main()
