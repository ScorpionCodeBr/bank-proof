"""Testes unitários do pacote de auditoria independente (bankproof.audit_package)."""
from __future__ import annotations

import json
from pathlib import Path

from bankproof.audit_package import (
    ADVISORY_REPORT_FILE,
    MANIFEST_FILE,
    PAYLOAD_FILE,
    export_audit_package,
    main,
    verify_audit_package,
)
from bankproof.pilot import run_and_export


def test_export_e_verify_bundle_valido_passa(tmp_path: Path):
    bundle = run_and_export(days=3)
    pkg_dir = tmp_path / "pkg"
    exported = export_audit_package(bundle, pkg_dir)
    assert exported["verdict"] == "PASS"
    assert len(exported["package_sha256"]) == 64

    verified = verify_audit_package(pkg_dir)
    assert verified["verdict"] == "PASS"
    assert verified["failures"] == []
    assert verified["files_verified"] == 3
    assert verified["package_sha256"] == exported["package_sha256"]


def test_detecta_adulteracao_em_payload_json(tmp_path: Path):
    bundle = run_and_export(days=2)
    pkg_dir = tmp_path / "pkg_tampered"
    export_audit_package(bundle, pkg_dir)

    payload_path = pkg_dir / PAYLOAD_FILE
    data = json.loads(payload_path.read_text(encoding="utf-8"))
    data["publications"][0]["object"]["liabilities_total"] += 1
    payload_path.write_text(json.dumps(data), encoding="utf-8")

    verified = verify_audit_package(pkg_dir)
    assert verified["verdict"] == "FAILED"
    assert any("SHA-256 divergente" in f for f in verified["failures"])


def test_nao_confia_em_advisory_report_forjado(tmp_path: Path):
    bundle = run_and_export(days=2)
    pkg_dir = tmp_path / "pkg_forged_report"
    export_audit_package(bundle, pkg_dir)

    adv_path = pkg_dir / ADVISORY_REPORT_FILE
    adv = json.loads(adv_path.read_text(encoding="utf-8"))
    adv["verdict"] = "FORGED"
    adv_path.write_text(json.dumps(adv), encoding="utf-8")

    verified = verify_audit_package(pkg_dir)
    assert verified["verdict"] == "FAILED"
    assert any("diverge da re-verificação" in f for f in verified["failures"])


def test_rejeita_path_traversal_no_manifesto(tmp_path: Path):
    bundle = run_and_export(days=2)
    pkg_dir = tmp_path / "pkg_traversal"
    export_audit_package(bundle, pkg_dir)

    manifest_path = pkg_dir / MANIFEST_FILE
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["files"]["../escape.txt"] = {"bytes": 1, "sha256": "0" * 64}
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    verified = verify_audit_package(pkg_dir)
    assert verified["verdict"] == "FAILED"
    assert any("caminho não permitido" in f for f in verified["failures"])


def test_cli_export_e_verify_roundtrip(tmp_path: Path):
    bundle = run_and_export(days=2)
    src_file = tmp_path / "bundle.json"
    src_file.write_text(json.dumps(bundle), encoding="utf-8")
    pkg_dir = tmp_path / "out_pkg"

    assert main(["export", str(src_file), str(pkg_dir)]) == 0
    assert main(["verify", str(pkg_dir), "--json"]) == 0
