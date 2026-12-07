"""Generate the synthetic liabilities file (deterministic, seed 42).

12,400 pseudonymised accounts summing to exactly USD 920,000,000.
Run: python examples/generate_synthetic_liabilities.py
The file is generated locally and is NOT committed to the repo,
to keep the repository small; the demo regenerates it in memory
when the file is absent.
"""
import json
import random
from pathlib import Path

TOTAL = 920_000_000
N = 12_400


def generate(seed: int = 42) -> dict[str, int]:
    random.seed(seed)
    weights = [random.random() + 0.1 for _ in range(N)]
    s = sum(weights)
    balances: dict[str, int] = {}
    acc = 0
    for i, w in enumerate(weights):
        v = int(TOTAL * w / s) if i < N - 1 else TOTAL - acc
        balances[f"acct-{i:05d}"] = v
        acc += v
    assert sum(balances.values()) == TOTAL
    return balances


if __name__ == "__main__":
    out = Path(__file__).with_name("synthetic_liabilities.json")
    out.write_text(json.dumps(generate()))
    print(f"wrote {out} ({N} accounts, total {TOTAL})")
