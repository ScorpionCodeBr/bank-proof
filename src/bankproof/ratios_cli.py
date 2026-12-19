"""CLI standalone para avaliação de índices regulatórios (ratios.py) do BankProof.

Mantida em módulo separado (``python -m bankproof.ratios_cli``) para não
alterar o contrato congelado de ``bankproof verify`` (``spec/FORMAT-V1.md``).
Sempre exibe aviso explícito separando checagem de índices declarados de
verificação criptográfica de passivos/ativos.
"""
from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

from .ratios import Snapshot, check_snapshot_v2

_DECIMAL_FIELDS = frozenset({
    "assets_total",
    "liabilities_total",
    "equity_total",
    "cet1",
    "tier1",
    "total_capital",
    "rwa",
    "total_exposure",
    "hqla",
    "net_cash_outflows_30d",
    "available_stable_funding",
    "required_stable_funding",
    "rwa_standardised",
    "rwa_pre_floor",
    "rwa_irb_credit",
    "epsilon",
})

_HONEST_NOTE = (
    "Esta verificação avalia índices regulatórios (Basileia III) sobre os "
    "números declarados no JSON; não substitui verificação criptográfica de "
    "passivos/ativos nem auditoria independente."
)


def evaluate_snapshot_dict(raw: dict[str, Any]) -> dict[str, Any]:
    """Constrói ``Snapshot`` a partir de dict JSON e executa ``check_snapshot_v2``."""
    if not isinstance(raw, dict):
        raise ValueError("snapshot JSON deve ser um objeto dict")
    valid_fields = set(Snapshot.__dataclass_fields__.keys())
    kwargs: dict[str, Any] = {}
    for key, val in raw.items():
        if key not in valid_fields:
            continue
        if key in _DECIMAL_FIELDS and val is not None:
            if isinstance(val, bool) or isinstance(val, float):
                raise ValueError(f"campo monetário {key!r} não aceita bool nem float: {val!r}")
            kwargs[key] = Decimal(str(val))
        else:
            kwargs[key] = val

    snap = Snapshot(**kwargs)
    result = check_snapshot_v2(snap)
    return {
        "verdict": result.status,
        "checks": [
            {
                "name": c.name,
                "passed": c.passed,
                "value": str(c.value) if c.value is not None else None,
                "minimum": str(c.minimum),
                "detail": c.detail,
            }
            for c in result.checks
        ],
        "reasons": list(result.reasons),
        "flags": list(result.flags),
        "limitation": _HONEST_NOTE,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m bankproof.ratios_cli",
        description="Avalia índices regulatórios (check_snapshot_v2) de um snapshot JSON.",
    )
    parser.add_argument("file", type=Path, help="Arquivo JSON com os campos de Snapshot")
    args = parser.parse_args(argv)
    try:
        raw = json.loads(args.file.read_text(encoding="utf-8"))
        report = evaluate_snapshot_dict(raw)
    except (OSError, UnicodeDecodeError, ValueError, TypeError) as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if report["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
