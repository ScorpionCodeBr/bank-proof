"""Basel III ratio checks — pure functions over a reported snapshot.

These functions check *reported* numbers against *stated* rules.
They cannot detect lying at the data-entry door; see
docs/07-threat-model-and-limits.md.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    """One reported balance-sheet snapshot. All amounts in one currency."""
    assets_total: float
    liabilities_total: float
    equity_total: float
    cet1: float
    tier1: float
    total_capital: float
    rwa: float
    total_exposure: float
    hqla: float
    net_cash_outflows_30d: float
    available_stable_funding: float
    required_stable_funding: float
    # Basel minima, with buffers included where applicable.
    # Defaults are Basel floors; a deployment must publish its own.
    cet1_min: float = 0.045          # 4.5% (+ buffers in production)
    tier1_min: float = 0.06          # 6%
    total_capital_min: float = 0.08  # 8%
    leverage_min: float = 0.03       # 3%
    lcr_min: float = 1.0             # 100%
    nsfr_min: float = 1.0            # 100%


@dataclass(frozen=True)
class Check:
    name: str
    value: float | None
    minimum: float
    passed: bool
    detail: str


def _ratio(numerator: float, denominator: float) -> float | None:
    if denominator <= 0:
        return None
    return numerator / denominator


def check_snapshot(s: Snapshot) -> list[Check]:
    """Check invariants 1-7 from docs/02-formal-model.md."""
    checks: list[Check] = []
    identity_ok = abs(s.assets_total - (s.liabilities_total + s.equity_total)) <= 0.01
    checks.append(Check("balance-sheet identity  A = L + E",
                         s.assets_total - (s.liabilities_total + s.equity_total),
                         0.0, identity_ok,
                         "Assets must equal liabilities + equity (tolerance 0.01)"))
    for name, num, den, minimum in [
        ("CET1 / RWA", s.cet1, s.rwa, s.cet1_min),
        ("Tier 1 / RWA", s.tier1, s.rwa, s.tier1_min),
        ("Total capital / RWA", s.total_capital, s.rwa, s.total_capital_min),
        ("Leverage  Tier 1 / exposure", s.tier1, s.total_exposure, s.leverage_min),
        ("LCR  HQLA / outflows (30d)", s.hqla, s.net_cash_outflows_30d, s.lcr_min),
        ("NSFR  ASF / RSF", s.available_stable_funding, s.required_stable_funding, s.nsfr_min),
    ]:
        value = _ratio(num, den)
        passed = value is not None and value >= minimum
        checks.append(Check(name, value, minimum, passed,
                            f"{value:.2%}" if value is not None else "undefined (denominator <= 0)"))
    return checks


def verdict(checks: list[Check]) -> str:
    return "PASS" if all(c.passed for c in checks) else "FAIL"
