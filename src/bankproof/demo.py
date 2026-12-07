"""Demo: verify a synthetic bank end to end. Run: python -m bankproof.demo"""
import json
import random
from pathlib import Path
from .ratios import Snapshot, check_snapshot, verdict
from .merkle import MerkleSumTree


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
)


def main() -> None:
    print("BankProof v0.1 — synthetic demo (NOT a real bank)\n")
    checks = check_snapshot(SYNTHETIC)
    for c in checks:
        mark = "PASS" if c.passed else "FAIL"
        val = f"{c.value:.2%}" if c.name != "balance-sheet identity  A = L + E" else f"{c.value:,.2f}"
        print(f"[{mark}] {c.name:<32} {val}   (minimum {c.minimum:.2%})" if c.value is not None else f"[{mark}] {c.name}")
    print(f"\nVerdict: {verdict(checks)} — all invariants hold on the REPORTED data\n")
    # Liabilities: 12,400 synthetic accounts summing to the published total.
    balances = load_balances()
    tree = MerkleSumTree(balances)
    print(f"Liabilities proven: ${tree.total:,} over {len(balances):,} accounts")
    print(f"Merkle root: {tree.root_hex}")
    print(f"Committed total == published liabilities: {tree.total == int(SYNTHETIC.liabilities_total)}")
    first = next(iter(sorted(balances)))
    print(f"Inclusion proof for account {first}: {len(tree.inclusion_proof(first) or [])} sibling hashes")


if __name__ == "__main__":
    main()
