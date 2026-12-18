"""Adopter command line: verify a proof object or bundle as a stranger.

    python -m bankproof verify <file.json> [--json]
    python -m bankproof demo          # synthetic demo (default, no args)

The verify path is the v1.0 "standard others can adopt" surface: a
third party who received a proof object (encoding v1) or an exported
pilot bundle (``bankproof-pilot-bundle-v1``) re-runs the checks from
the file alone, without trusting the publisher's verdict field.

Exit codes: 0 = PASS, 1 = FAILED or INCOMPLETE (a required check
could not be performed — never reported as success), 2 = usage or
input error (missing file, invalid JSON, unrecognised shape).

Honest limit, printed with every verdict: PASS means the reported
numbers satisfy the stated rules and the committed liabilities match
the supplied list. It does not prove the inputs were honest, that no
account was omitted from a list nobody checked, or that a real bank
is solvent. See docs/07-threat-model-and-limits.md.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .verify import verify_snapshot

BUNDLE_FORMAT = "bankproof-pilot-bundle-v1"

HONEST_LIMIT = (
    "PASS means the reported numbers satisfy the stated rules and "
    "the committed liabilities match the supplied list; it does not "
    "prove honest inputs, a complete account list, or real solvency. "
    "Basel ratio minima (CET1/LCR/NSFR/leverage) are not checked by "
    "this command; they depend on jurisdiction and buffers and are "
    "computed by the ratios module / demo, not by verify."
)


def verify_payload(payload) -> dict:
    """Verify a parsed proof object or pilot bundle. Fail-closed.

    Returns a JSON-serialisable report with ``kind``, ``verdict``
    (PASS / FAILED / INCOMPLETE), per-item results and limitations.
    Raises ValueError only for an unrecognised top-level shape.
    """
    if not isinstance(payload, dict):
        raise ValueError("top-level JSON value must be an object")
    if payload.get("format") == BUNDLE_FORMAT:
        return _verify_bundle(payload)
    if "snapshot_id" in payload or "encoding_version" in payload:
        result = verify_snapshot(payload)
        return {"kind": "proof-object", **result}
    raise ValueError(
        "unrecognised input: expected a proof object (encoding v1) "
        f"or a {BUNDLE_FORMAT} bundle")


def _verify_bundle(bundle: dict) -> dict:
    # Imported here so `verify` on a single object stays light and
    # the auditor/pilot machinery loads only for bundles.
    from .auditor import audit_bundle, verify_attestation

    publications = bundle.get("publications")
    if not isinstance(publications, list) or not publications:
        return {"kind": "bundle", "verdict": "INCOMPLETE",
                "days": [], "failures": ["bundle has no publications"],
                "limitations": [HONEST_LIMIT]}
    try:
        attestation = audit_bundle(bundle)
    except (KeyError, TypeError, ValueError) as exc:
        return {"kind": "bundle", "verdict": "FAILED", "days": [],
                "failures": [f"bundle could not be audited: {exc}"],
                "limitations": [HONEST_LIMIT]}
    stranger = verify_attestation(attestation, bundle)
    summary = attestation["summary"]
    failures = list(stranger["failures"])
    if summary.get("DISPUTED"):
        failures.append(
            f"{summary['DISPUTED']} day(s) DISPUTED by the auditor "
            "re-verification")
    verdict = "FAILED" if failures else "PASS"
    # The top-level "emulated" flag is unsigned: flipping it must not
    # turn a synthetic bundle into an apparently real one. The signed
    # per-day objects carry the label (reconciliation.emulated is in
    # the canonical hash), so derive it from them; the unsigned flag
    # can only add the warning, never remove it.
    signed_emulated = any(
        isinstance(pub, dict)
        and isinstance(pub.get("object"), dict)
        and isinstance(pub["object"].get("reconciliation"), dict)
        and pub["object"]["reconciliation"].get("emulated") is True
        for pub in publications)
    return {
        "kind": "bundle",
        "verdict": verdict,
        "emulated": bool(bundle.get("emulated")) or signed_emulated,
        "days": [{"date": d["date"], "status": d["status"],
                  "findings": d["findings"]}
                 for d in attestation["days"]],
        "summary": summary,
        "failures": failures,
        "limitations": [
            HONEST_LIMIT,
            "bundle audit re-verifies signatures, roots, totals, "
            "chain and reconciliation arithmetic from the bundle "
            "alone; it cannot see accounts the publisher omitted",
            "the bank key is taken from the bundle itself "
            "(key_log_entry): PASS proves internal consistency "
            "under that self-asserted key, not that the key "
            "belongs to a real bank; identity needs an external "
            "key-transparency log",
        ],
    }


def _safe(text) -> str:
    """One-line, length-capped rendering of untrusted file content.

    A crafted snapshot_id containing newlines or ANSI escapes could
    otherwise forge a second "PASS" verdict line in a terminal or
    log, and a megabyte-long id would flood the output.
    """
    cleaned = "".join(
        ch if ch.isprintable() else "?" for ch in str(text))
    return cleaned[:80] + ("..." if len(cleaned) > 80 else "")


def _render(report: dict) -> str:
    lines = [f"BankProof verify — {report['kind']}: {report['verdict']}"]
    if report["kind"] == "proof-object":
        lines.append(f"snapshot_id: {_safe(report.get('snapshot_id'))}")
        for name, check in report["checks"].items():
            lines.append(
                f"  [{check['status']:<11}] {name}: {check['detail']}")
    else:
        if report.get("emulated"):
            lines.append("emulated bundle (synthetic; NOT a real bank)")
        for day in report["days"]:
            lines.append(f"  {day['date']}  {day['status']}")
            for finding in day["findings"]:
                if isinstance(finding, dict):
                    lines.append(
                        f"      - {finding.get('code', 'FINDING')}: "
                        f"{finding.get('detail', '')}")
                else:
                    lines.append(f"      - {finding}")
    for failure in report.get("failures", []):
        lines.append(f"FAILURE: {failure}")
    for limit in report.get("limitations", []):
        lines.append(f"limit: {limit}")
    lines.append(f"limit: {HONEST_LIMIT}")
    return "\n".join(lines)


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] == "demo":
        from .demo import main as demo_main
        demo_main()
        return 0
    parser = argparse.ArgumentParser(
        prog="python -m bankproof",
        description="Verify a BankProof proof object or bundle, "
                    "or run the synthetic demo.")
    sub = parser.add_subparsers(dest="command", required=True)
    verify = sub.add_parser(
        "verify", help="verify a proof-object or bundle JSON file")
    verify.add_argument("file", help="path to the JSON file")
    verify.add_argument("--json", action="store_true",
                        help="emit the report as JSON")
    sub.add_parser("demo", help="run the synthetic demo")
    args = parser.parse_args(argv)
    if args.command == "demo":
        from .demo import main as demo_main
        demo_main()
        return 0
    try:
        payload = json.loads(Path(args.file).read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"error: cannot read {args.file}: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"error: {args.file} is not valid JSON: {exc}",
              file=sys.stderr)
        return 2
    except ValueError:
        # json.loads raises a plain ValueError (not JSONDecodeError)
        # for an integer literal past Python's digit limit: a
        # crafted 5,000-digit amount crashed the CLI with a
        # traceback instead of the documented input error
        # (round 327). No proof-object integer needs 4,300 digits.
        print(f"error: {args.file} contains an integer too large "
              "to be a proof object", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print(f"error: {args.file} is not UTF-8 text "
              "(a proof object is a JSON text file)", file=sys.stderr)
        return 2
    except RecursionError:
        print(f"error: {args.file} is nested too deeply to be a "
              "proof object", file=sys.stderr)
        return 2
    try:
        report = verify_payload(payload)
    except RecursionError:
        print(f"error: {args.file} is nested too deeply to be a "
              "proof object", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(_render(report))
    return 0 if report["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
