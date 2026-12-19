"""Testes unitários para bankproof.ratios_cli."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from bankproof.ratios_cli import evaluate_snapshot_dict, main


def _base_snapshot() -> dict:
    return {
        "assets_total": "1000",
        "liabilities_total": "850",
        "equity_total": "150",
        "cet1": "120",
        "tier1": "130",
        "total_capital": "150",
        "rwa": "800",
        "total_exposure": "1000",
        "hqla": "200",
        "net_cash_outflows_30d": "150",
        "available_stable_funding": "900",
        "required_stable_funding": "800",
    }


def test_snapshot_sem_requisitos_declarados_fica_incompleto():
    report = evaluate_snapshot_dict(_base_snapshot())
    assert report["verdict"] == "INCOMPLETE"
    assert "não substitui verificação criptográfica" in report["limitation"]


def test_recusa_float_em_campo_monetario():
    bad = _base_snapshot()
    bad["assets_total"] = 1000.5
    with pytest.raises(ValueError, match="não aceita bool nem float"):
        evaluate_snapshot_dict(bad)


def test_cli_retorna_codigo_1_para_incompleto_e_2_para_erro(tmp_path: Path):
    p = tmp_path / "snap.json"
    p.write_text(json.dumps(_base_snapshot()), encoding="utf-8")
    assert main([str(p)]) == 1
    assert main([str(tmp_path / "inexistente.json")]) == 2
