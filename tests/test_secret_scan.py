"""Tests for scripts/secret_scan.py (v0.2 cybersecurity gate).

Stdlib only, plain test functions, no fixtures: runnable under
pytest and standalone (``python3 tests/test_secret_scan.py``).
Every synthetic credential below is built by concatenation, so no
literal credential shape ever appears in this file and the scanner
passes clean on its own test suite. All values are invented.
"""
import contextlib
import importlib.util
import io
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def load_scan_module():
    spec = importlib.util.spec_from_file_location(
        "secret_scan", REPO_ROOT / "scripts" / "secret_scan.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


scan = load_scan_module()


def scan_one(content, name="sample.txt"):
    """Write content to a temp tree; return (findings, scanned)."""
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / name
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content, encoding="utf-8")
        return scan.scan_paths([tmp])


def rules_for(content, name="sample.txt"):
    findings, _ = scan_one(content, name)
    return [rule for _, _, rule in findings]


def test_clean_tree_passes():
    findings, scanned = scan_one(
        "ordinary documentation\nno credentials here\n")
    assert findings == []
    assert scanned == 1


def test_pem_private_key_detected():
    header = "-----BEGIN " + "RSA " + "PRIVATE " + "KEY-----"
    assert rules_for(header + "\nnot-a-real-key\n") == [
        "pem-private-key"]


def test_github_token_detected():
    token = "gh" + "p_" + "Ab3" * 12
    assert rules_for(f"value {token}\n") == ["github-token"]
    fine_grained = "github" + "_pat_" + "Cd4" * 8
    assert rules_for(f"value {fine_grained}\n") == ["github-token"]


def test_aws_access_key_detected():
    key = "AK" + "IA" + "Z7Q2" * 4
    assert rules_for(f"value {key}\n") == ["aws-access-key"]


def test_slack_token_detected():
    token = "xo" + "xb-" + "1234567890" + "-" + "abcdefghij"
    assert rules_for(f"value {token}\n") == ["slack-token"]


def test_google_api_key_detected():
    key = "AI" + "za" + "Sy" + "Ef5" * 11
    assert rules_for(f"value {key}\n") == ["google-api-key"]


def test_url_embedded_password_detected():
    url = ("https://operator:" + "Tr0ub4dor&3"
           + "@" + "internal.invalid/path")
    assert rules_for(f"endpoint {url}\n") == [
        "url-embedded-password"]


def test_generic_secret_assignment_detected():
    line = "api" + "_key = \"" + "Qw9Er8Ty7Ui6" + "\""
    assert rules_for(line + "\n") == ["generic-secret-assignment"]
    line = "pass" + "word: '" + "correct-horse-9" + "'"
    assert rules_for(line + "\n") == ["generic-secret-assignment"]


def test_placeholder_values_suppressed():
    for value in ("example-value-1", "synthetic-fixture",
                  "changeme-please", "xxxx-xxxx-xxxx",
                  "aaaaaaaaaaaa", "<insert-here>"):
        line = "api" + "_key = \"" + value + "\""
        assert rules_for(line + "\n") == [], value
    url = ("https://operator:" + "example-password"
           + "@" + "host.invalid/")
    assert rules_for(url + "\n") == []


def test_allow_marker_suppresses_line():
    token = "gh" + "p_" + "Ab3" * 12
    line = (f"fixture {token}  # secret-scan: allow "
            "synthetic test fixture, invented value")
    assert rules_for(line + "\n") == []


def test_binary_file_skipped():
    token = "gh" + "p_" + "Ab3" * 12
    findings, scanned = scan_one(
        b"\x00\x01\x02" + token.encode(), name="blob.bin")
    assert findings == []
    assert scanned == 0


def test_skipped_directories_not_scanned():
    token = "gh" + "p_" + "Ab3" * 12
    with tempfile.TemporaryDirectory() as tmp:
        hidden = Path(tmp) / ".git"
        hidden.mkdir()
        (hidden / "config").write_text(token, encoding="utf-8")
        findings, scanned = scan.scan_paths([tmp])
    assert findings == []
    assert scanned == 0


def test_finding_output_never_contains_secret():
    token = "gh" + "p_" + "Ab3" * 12
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "leak.txt").write_text(
            f"value {token}\n", encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), \
                contextlib.redirect_stderr(err):
            code = scan.main([tmp])
    assert code == 1
    assert token not in out.getvalue()
    assert token not in err.getvalue()
    assert "github-token" in out.getvalue()


def test_exit_codes_clean_and_usage_error():
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "ok.txt").write_text(
            "clean\n", encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            assert scan.main([tmp]) == 0
            assert scan.main([str(Path(tmp) / "missing")]) == 2
            assert scan.main(["--no-such-option"]) == 2


def test_scanner_passes_on_itself_and_its_tests():
    findings, scanned = scan.scan_paths([
        str(REPO_ROOT / "scripts" / "secret_scan.py"),
        str(Path(__file__)),
    ])
    assert scanned == 2
    assert findings == []


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    for name, fn in tests:
        fn()
        print(f"ok {name}")
    print(f"{len(tests)}/{len(tests)} secret-scan tests passed")
