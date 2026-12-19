"""Exportação e verificação independente de pacotes de auditoria BankProof.

Formato: ``bankproof-audit-package-v1``.

Um terceiro desconfiado recebe um diretório contendo:
- ``payload.json``: o objeto de prova (encoding v1) ou bundle piloto bruto;
- ``advisory_report.json``: cópia informativa do relatório na exportação
  (NUNCA confiada na verificação — o verificador sempre recalcula tudo a
  partir de ``payload.json``);
- ``README.txt``: instruções offline de conferência;
- ``manifest.json``: lista de arquivos relativos com seus ``SHA-256``,
  limite honesto e ``package_sha256`` sobre o corpo canônico do manifesto.

Política fail-closed:
- Rejeita symlinks, caminhos absolutos e travessia ``..`` no manifesto;
- Rejeita qualquer divergência de ``SHA-256`` (arquivo ou manifesto);
- Reexecuta ``bankproof.cli.verify_payload`` do zero sobre ``payload.json``
  e falha se o relatório informativo divergir do recálculo.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

from .cli import HONEST_LIMIT, verify_payload

PACKAGE_FORMAT = "bankproof-audit-package-v1"
MANIFEST_FILE = "manifest.json"
PAYLOAD_FILE = "payload.json"
ADVISORY_REPORT_FILE = "advisory_report.json"
README_FILE = "README.txt"


def _canonical_bytes(data: Any) -> bytes:
    return json.dumps(
        data, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def _sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _safe_relative_path(package_dir: Path, rel_name: str) -> Path:
    if not isinstance(rel_name, str) or not rel_name:
        raise ValueError("nome de arquivo vazio no manifesto")
    rel = Path(rel_name)
    if rel.is_absolute() or ".." in rel.parts or len(rel.parts) != 1:
        raise ValueError(f"caminho não permitido no manifesto: {rel_name!r}")
    candidate = package_dir / rel
    if candidate.is_symlink():
        raise ValueError(f"symlink não permitido no pacote: {rel_name!r}")
    resolved_root = package_dir.resolve()
    resolved_target = candidate.resolve()
    if resolved_target.parent != resolved_root:
        raise ValueError(f"arquivo fora do diretório do pacote: {rel_name!r}")
    return candidate


def _readme_text() -> str:
    return (
        "BankProof — Pacote de Auditoria Independente (v1)\n"
        "=================================================\n\n"
        "Como verificar offline sem confiar no emissor:\n"
        "  python3 -m bankproof.audit_package verify .\n\n"
        "O comando recalcula o SHA-256 de cada arquivo e reexecuta\n"
        "todas as verificações criptográficas e aritméticas diretamente\n"
        "sobre payload.json (ignorando qualquer veredito pré-escrito).\n\n"
        f"Limite honesto:\n  {HONEST_LIMIT}\n"
    )


def export_audit_package(payload: dict[str, Any], out_dir: Path) -> dict[str, Any]:
    """Exporta um payload BankProof validado em um pacote auto-verificável."""
    report = verify_payload(payload)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    payload_bytes = (
        json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")
    report_bytes = (
        json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    ).encode("utf-8")
    readme_bytes = _readme_text().encode("utf-8")

    files_to_write = (
        (PAYLOAD_FILE, payload_bytes),
        (ADVISORY_REPORT_FILE, report_bytes),
        (README_FILE, readme_bytes),
    )
    entries: dict[str, dict[str, Any]] = {}
    for filename, raw in files_to_write:
        target = out / filename
        target.write_bytes(raw)
        entries[filename] = {
            "bytes": len(raw),
            "sha256": _sha256_bytes(raw),
        }

    manifest_core = {
        "format": PACKAGE_FORMAT,
        "payload_file": PAYLOAD_FILE,
        "advisory_report_file": ADVISORY_REPORT_FILE,
        "files": entries,
        "honest_limit": HONEST_LIMIT,
    }
    manifest = {
        **manifest_core,
        "package_sha256": _sha256_bytes(_canonical_bytes(manifest_core)),
    }
    (out / MANIFEST_FILE).write_text(
        json.dumps(manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return {
        "format": PACKAGE_FORMAT,
        "out_dir": str(out),
        "verdict": report["verdict"],
        "package_sha256": manifest["package_sha256"],
        "files": entries,
    }


def verify_audit_package(package_dir: Path) -> dict[str, Any]:
    """Verifica integridade do manifesto, hashes e reexecuta verify_payload."""
    root = Path(package_dir)
    failures: list[str] = []

    manifest_path = root / MANIFEST_FILE
    if not root.is_dir() or manifest_path.is_symlink() or not manifest_path.is_file():
        return {
            "kind": "audit-package",
            "verdict": "FAILED",
            "failures": [f"manifesto ausente ou inválido em {root}"],
            "limitations": [HONEST_LIMIT],
        }

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as exc:
        return {
            "kind": "audit-package",
            "verdict": "FAILED",
            "failures": [f"não foi possível ler {MANIFEST_FILE}: {exc}"],
            "limitations": [HONEST_LIMIT],
        }

    if not isinstance(manifest, dict) or manifest.get("format") != PACKAGE_FORMAT:
        return {
            "kind": "audit-package",
            "verdict": "FAILED",
            "failures": [f"formato de pacote não reconhecido (esperado {PACKAGE_FORMAT})"],
            "limitations": [HONEST_LIMIT],
        }

    declared_pkg_sha = manifest.get("package_sha256")
    manifest_core = {k: v for k, v in manifest.items() if k != "package_sha256"}
    expected_pkg_sha = _sha256_bytes(_canonical_bytes(manifest_core))
    if declared_pkg_sha != expected_pkg_sha:
        failures.append(
            "package_sha256 do manifesto não confere com o conteúdo canônico"
        )

    files_map = manifest.get("files")
    if not isinstance(files_map, dict) or PAYLOAD_FILE not in files_map:
        failures.append("manifesto não declara files/payload.json")
        return {
            "kind": "audit-package",
            "verdict": "FAILED",
            "package_sha256": expected_pkg_sha,
            "failures": failures,
            "limitations": [HONEST_LIMIT],
        }

    checked_files: dict[str, str] = {}
    for rel_name, meta in sorted(files_map.items()):
        if not isinstance(meta, dict) or not isinstance(meta.get("sha256"), str):
            failures.append(f"metadados inválidos no manifesto para {rel_name!r}")
            continue
        try:
            target = _safe_relative_path(root, rel_name)
        except ValueError as exc:
            failures.append(str(exc))
            continue
        if not target.is_file():
            failures.append(f"arquivo declarado ausente: {rel_name}")
            continue
        actual_sha = _sha256_file(target)
        actual_size = target.stat().st_size
        checked_files[rel_name] = actual_sha
        if actual_sha != meta["sha256"]:
            failures.append(f"SHA-256 divergente em {rel_name}")
        if meta.get("bytes") != actual_size:
            failures.append(f"tamanho em bytes divergente em {rel_name}")

    payload_report: dict[str, Any] | None = None
    try:
        payload_path = _safe_relative_path(root, PAYLOAD_FILE)
        payload = json.loads(payload_path.read_text(encoding="utf-8"))
        payload_report = verify_payload(payload)
    except (OSError, UnicodeDecodeError, ValueError, RecursionError) as exc:
        failures.append(f"falha ao verificar {PAYLOAD_FILE}: {exc}")

    # Confere se o relatório informativo (caso exista) condiz com o recálculo.
    advisory_name = manifest.get("advisory_report_file")
    if payload_report is not None and isinstance(advisory_name, str):
        try:
            advisory_path = _safe_relative_path(root, advisory_name)
            if advisory_path.is_file():
                advisory = json.loads(advisory_path.read_text(encoding="utf-8"))
                if advisory != payload_report:
                    failures.append(
                        f"{advisory_name} diverge da re-verificação independente"
                    )
        except (OSError, UnicodeDecodeError, ValueError, RecursionError) as exc:
            failures.append(f"falha ao ler {advisory_name}: {exc}")

    if failures:
        verdict = "FAILED"
    elif payload_report is None:
        verdict = "FAILED"
    else:
        verdict = payload_report["verdict"]

    return {
        "kind": "audit-package",
        "format": PACKAGE_FORMAT,
        "verdict": verdict,
        "package_sha256": expected_pkg_sha,
        "files_verified": len(checked_files),
        "payload_report": payload_report,
        "failures": failures,
        "limitations": [HONEST_LIMIT],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m bankproof.audit_package",
        description="Exporta ou verifica um pacote de auditoria independente BankProof.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_exp = sub.add_parser("export", help="exporta um JSON BankProof em pacote verificável")
    p_exp.add_argument("input_file", type=Path, help="arquivo JSON de prova ou bundle")
    p_exp.add_argument("out_dir", type=Path, help="diretório de destino do pacote")

    p_ver = sub.add_parser("verify", help="verifica um pacote de auditoria offline")
    p_ver.add_argument("package_dir", type=Path, help="diretório do pacote")
    p_ver.add_argument("--json", action="store_true", help="saída em JSON")

    args = parser.parse_args(argv)

    if args.command == "export":
        try:
            payload = json.loads(args.input_file.read_text(encoding="utf-8"))
            summary = export_audit_package(payload, args.out_dir)
        except (OSError, UnicodeDecodeError, ValueError, RecursionError) as exc:
            print(f"erro: {exc}", file=sys.stderr)
            return 2
        print(json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False))
        return 0

    result = verify_audit_package(args.package_dir)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
    else:
        print(f"BankProof audit-package: {result['verdict']}")
        if "package_sha256" in result:
            print(f"package_sha256: {result['package_sha256']}")
        for f in result.get("failures", []):
            print(f"FALHA: {f}")
        print(f"limite: {HONEST_LIMIT}")
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
