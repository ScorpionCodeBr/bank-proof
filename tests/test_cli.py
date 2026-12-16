"""Adopter CLI: a stranger verifies from the file alone (v1.0)."""
import copy
import json
from pathlib import Path

from bankproof.cli import main, verify_payload
from bankproof.pilot import run_and_export

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "spec" / "proof-object.example.json"


def _example():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def test_example_verifies_incomplete_never_pass():
    report = verify_payload(_example())
    assert report["kind"] == "proof-object"
    assert report["verdict"] == "INCOMPLETE"


def test_tampered_total_fails():
    obj = copy.deepcopy(_example())
    obj["liabilities_total"] += 1
    report = verify_payload(obj)
    assert report["verdict"] == "FAILED"
    assert any("totals" in f for f in report["failures"])


def test_publisher_verdict_is_not_echoed():
    obj = copy.deepcopy(_example())
    obj["verdict"] = "PASS"
    obj["liabilities_total"] += 1
    assert verify_payload(obj)["verdict"] == "FAILED"


def test_unknown_encoding_version_never_passes():
    obj = copy.deepcopy(_example())
    obj["encoding_version"] = 99
    assert verify_payload(obj)["verdict"] != "PASS"


def test_bundle_passes_and_tampered_bundle_fails():
    bundle = run_and_export(days=6)
    report = verify_payload(bundle)
    assert report["kind"] == "bundle"
    assert report["verdict"] == "PASS"
    assert report["emulated"] is True
    broken = copy.deepcopy(bundle)
    broken["publications"][0]["object"]["liabilities_total"] += 1
    assert verify_payload(broken)["verdict"] == "FAILED"


def test_empty_bundle_is_incomplete():
    report = verify_payload(
        {"format": "bankproof-pilot-bundle-v1", "publications": []})
    assert report["verdict"] == "INCOMPLETE"


def test_unrecognised_shape_raises():
    try:
        verify_payload({"hello": "world"})
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_cli_exit_codes(tmp_path, capsys):
    assert main(["verify", str(EXAMPLE)]) == 1  # INCOMPLETE
    out = capsys.readouterr().out
    assert "INCOMPLETE" in out
    assert "does not" in out  # honest limit printed

    bundle_file = tmp_path / "bundle.json"
    bundle_file.write_text(json.dumps(run_and_export(days=6)))
    assert main(["verify", str(bundle_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["verdict"] == "PASS"

    assert main(["verify", str(tmp_path / "missing.json")]) == 2
    bad = tmp_path / "bad.json"
    bad.write_text("{not json")
    assert main(["verify", str(bad)]) == 2
