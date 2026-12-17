"""Demo: verify a synthetic bank end to end. Run: python -m bankproof.demo"""
import json
import random
from pathlib import Path
from .ratios import Snapshot, check_snapshot_v2
from .merkle import MerkleSumTree
from . import __version__


def _generate_balances(total: int = 920_000_000, n: int = 12_400, seed: int = 42) -> dict[str, int]:
    """Deterministic synthetic accounts summing exactly to `total`."""
    random.seed(seed)
    weights = [random.random() + 0.1 for _ in range(n)]
    s = sum(weights)
    balances: dict[str, int] = {}
    acc = 0
    for i, w in enumerate(weights):
        v = int(total * w / s) if i < n - 1 else total - acc
        balances[f"acct-{i:05d}"] = v
        acc += v
    return balances


def load_balances() -> dict[str, int]:
    path = Path(__file__).resolve().parents[2] / "examples" / "synthetic_liabilities.json"
    if path.exists():
        return {k: int(v) for k, v in json.loads(path.read_text()).items()}
    return _generate_balances()

SYNTHETIC = Snapshot(
    assets_total=1_000_000_000, liabilities_total=920_000_000, equity_total=80_000_000,
    cet1=62_000_000, tier1=68_000_000, total_capital=78_000_000, rwa=500_000_000,
    total_exposure=1_115_000_000, hqla=320_000_000, net_cash_outflows_30d=250_000_000,
    available_stable_funding=850_000_000, required_stable_funding=780_000_000,
    # --- snapshot v0.2 (synthetic declarations; NOT a real bank) ---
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
    cet1_avg_30d=0.124, cet1_min_30d=0.124,
    lcr_avg_30d=1.28, lcr_min_30d=1.28,
    unrealised_loss_total=0, cet1_fair=62_000_000,
    valuation_date="2026-12-09", valuation_basis="gross",
)


def main() -> None:
    print(f"BankProof {__version__} — synthetic demo (NOT a real bank)\n")
    result = check_snapshot_v2(SYNTHETIC)
    for c in result.checks:
        mark = "PASS" if c.passed else "FAIL"
        val = f"{c.value:.2%}" if c.name != "balance-sheet identity  A = L + E" else f"{c.value:,.2f}"
        print(f"[{mark}] {c.name:<32} {val}   (minimum {c.minimum:.2%})" if c.value is not None else f"[{mark}] {c.name}")
    print(f"\nEffective CET1 minimum (4.5% + buffers + P2R): "
          f"{result.effective_cet1_min:.2%}" if result.effective_cet1_min is not None
          else "\nEffective CET1 minimum: INCOMPLETE (missing buffer fields)")
    print(f"CET1 / RWA pre-floor: {result.cet1_ratio_pre_floor:.2%}  "
          f"(reported, post-floor: {result.cet1_ratio:.2%})")
    print(f"RWA pre-floor: {SYNTHETIC.rwa_pre_floor:,}  floored RWA: "
          f"{result.floored_rwa:,}  reported RWA: {SYNTHETIC.rwa:,}")
    print(f"Output floor: {SYNTHETIC.floor_factor_bps / 100:.1f}% "
          f"({SYNTHETIC.jurisdiction}, {SYNTHETIC.floor_scope}, "
          f"as of {SYNTHETIC.floor_asof_date})")
    print(f"CET1 at fair value / RWA: {result.cet1_fair_ratio:.2%} "
          f"(dual basis, Invariant 10b, gross values)")
    print(f"\nVerdict: {result.status} — {'all minima hold on the REPORTED data' if result.status == 'PASS' else 'see reasons below'}")
    for reason in result.reasons:
        print(f"  - {reason}")
    for flag in result.flags:
        print(f"  FLAG: {flag}")
    # Liabilities: 12,400 synthetic accounts summing to the published total.
    balances = load_balances()
    tree = MerkleSumTree(balances)
    print(f"Liabilities proven: ${tree.total:,} over {len(balances):,} accounts")
    print(f"Merkle root: {tree.root_hex}")
    print(f"Committed total == published liabilities: {tree.total == int(SYNTHETIC.liabilities_total)}")
    first = next(iter(sorted(balances)))
    proof = tree.inclusion_proof(first)
    group_n = len(proof[0]) if proof and proof[0] is not None else 0
    main_n = len(proof[2]) if proof and proof[2] is not None else 0
    print(f"Inclusion proof for account {first}: {group_n} group leaf hashes + {main_n} main-proof steps")


if __name__ == "__main__":
    main()
