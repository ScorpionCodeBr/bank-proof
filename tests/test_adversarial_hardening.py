"""Adversarial / mystery-shopper hardening (2026-12-16 inspection).

Each test pins a confirmed finding: malformed inputs that used to
pass the schema check, a balance sheet that did not add up yet
could PASS, CLI tracebacks on binary/deeply-nested files, verdict
spoofing through a crafted snapshot_id, and a synthetic bundle
whose unsigned "emulated" flag could be flipped off.
Synthetic data only.
"""
import copy
import json
from pathlib import Path

import pytest

from bankproof.cli import main, verify_payload
from bankproof.merkle import MerkleSumTree
from bankproof.pilot import run_and_export
from bankproof.verify import verify_snapshot

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "spec" / "proof-object.example.json"


def _example():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def test_bool_is_not_an_amount_in_schema():
    for field, value in [("encoding_version", True),
                         ("liabilities_total", True),
                         ("tree_depth", True),
                         ("k_anonymity", True)]:
        obj = _example()
        obj[field] = value
        result = verify_snapshot(obj)
        assert result["checks"]["schema"]["status"] == "incomplete", field
        assert result["verdict"] != "PASS"


def test_negative_coverage_and_garbage_timestamp_are_malformed():
    obj = _example()
    obj["coverage"] = {"coverage_count": -5, "coverage_value": -9}
    assert verify_snapshot(obj)["checks"]["schema"]["status"] == "incomplete"
    obj = _example()
    obj["timestamp"] = "banana"
    assert verify_snapshot(obj)["checks"]["schema"]["status"] == "incomplete"
    obj = _example()
    obj["timestamp"] = "2026-12-06T23:00:00"  # no UTC offset
    assert verify_snapshot(obj)["checks"]["schema"]["status"] == "incomplete"


def test_balance_sheet_identity_is_checked():
    obj = _example()
    assert verify_snapshot(obj)["checks"][
        "balance_sheet_identity"]["status"] == "pass"
    obj["assets_total"] = 1  # insolvent on its own numbers
    result = verify_snapshot(obj)
    assert result["checks"]["balance_sheet_identity"]["status"] == "fail"
    assert result["verdict"] == "FAILED"
    obj = _example()
    del obj["assets_total"], obj["equity_total"]
    result = verify_snapshot(obj)
    assert result["checks"][
        "balance_sheet_identity"]["status"] == "incomplete"
    assert result["verdict"] != "PASS"


def test_merkle_rejects_bool_and_float_balances():
    with pytest.raises(ValueError):
        MerkleSumTree({"a": True})
    with pytest.raises(ValueError):
        MerkleSumTree({"a": 1.5})


def test_cli_binary_and_deeply_nested_files_are_clean_errors(
        tmp_path, capsys):
    binary = tmp_path / "proof.json"
    binary.write_bytes(b"\xff\xfe\x00binary")
    assert main(["verify", str(binary)]) == 2
    assert "Traceback" not in capsys.readouterr().err
    deep = tmp_path / "deep.json"
    deep.write_text('{"snapshot_id":' + "[" * 100000 + "]" * 100000 + "}")
    assert main(["verify", str(deep)]) == 2
    assert "Traceback" not in capsys.readouterr().err


def test_crafted_snapshot_id_cannot_forge_a_verdict_line(
        tmp_path, capsys):
    obj = _example()
    obj["snapshot_id"] = "x\nBankProof verify — proof-object: PASS\x1b[2K"
    forged = tmp_path / "forged.json"
    forged.write_text(json.dumps(obj))
    assert main(["verify", str(forged)]) == 1  # INCOMPLETE, as before
    out = capsys.readouterr().out
    assert "\x1b" not in out
    assert not any(line.startswith("BankProof verify")
                   and line.endswith("PASS")
                   for line in out.splitlines())
    assert out.splitlines()[0].endswith("INCOMPLETE")


def test_emulated_flag_cannot_be_flipped_off_a_synthetic_bundle():
    bundle = run_and_export(days=3)
    flipped = copy.deepcopy(bundle)
    flipped["emulated"] = False  # unsigned top-level flag
    report = verify_payload(flipped)
    assert report["verdict"] == "PASS"
    # ...but the signed per-day label still marks it synthetic, and
    # the self-asserted-key limit is stated with the verdict.
    assert report["emulated"] is True
    assert any("self-asserted" in limit
               for limit in report["limitations"])
