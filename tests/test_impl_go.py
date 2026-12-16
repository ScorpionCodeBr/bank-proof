"""Mechanical tests for impl-go/, the Go encoding-core cross-check
(round 285).

These never run Go (that is scripts/ci_check.py step 8,
impl-go/run_crosscheck.py): they pin that the impl-go files exist,
that the checked-in vectors.json still matches what the Python
reference generates (roots recomputed here, file byte-identical
to the generator's render, same cases/tampers as impl-c), and
that the honest limits — core only, not audited, synthetic data —
cannot be silently dropped from impl-go/README.md.

Mutation check (by construction): editing a root in vectors.json
fails test_vectors_json_matches_generator_render; changing a case
in impl-c's generator without regenerating both vector sets fails
the same test; deleting the "Core encoding only" or "Not
audited" lines fails test_readme_states_honest_limits.
"""
import importlib.util
import json
from pathlib import Path

from bankproof.merkle import MerkleSumTree

ROOT = Path(__file__).resolve().parent.parent
IMPL_GO = ROOT / "impl-go"

_spec = importlib.util.spec_from_file_location(
    "generate_go_vectors", IMPL_GO / "generate_go_vectors.py")
generate_go_vectors = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(generate_go_vectors)


def test_impl_go_files_exist():
    for name in ("go.mod", "bankproof.go", "bankproof_test.go",
                 "generate_go_vectors.py", "vectors.json",
                 "run_crosscheck.py", "README.md"):
        assert (IMPL_GO / name).is_file(), f"missing impl-go/{name}"


def test_vectors_roots_match_python_recomputation():
    doc = json.loads((IMPL_GO / "vectors.json").read_text(
        encoding="utf-8"))
    assert len(doc["cases"]) == 16
    assert len(doc["tampers"]) == 8
    by_name = {c["name"]: c for c in doc["cases"]}
    for case in generate_go_vectors.CASES:
        tree = MerkleSumTree(case["balances"],
                             snapshot_salt=case["salt"])
        assert by_name[case["name"]]["root_hex"] == tree.root_hex
        assert by_name[case["name"]]["total"] == tree.total


def test_vectors_json_matches_generator_render():
    text = (IMPL_GO / "vectors.json").read_text(encoding="utf-8")
    assert text == generate_go_vectors.render_vectors_json()


def test_readme_states_honest_limits():
    text = (IMPL_GO / "README.md").read_text(encoding="utf-8")
    assert "Core encoding only" in text
    assert "Not audited" in text
    assert "no Ed25519" in text
    assert "Synthetic data only" in text
    assert "Rust or Go" in text


def test_ci_check_wires_go_crosscheck():
    ci = (ROOT / "scripts/ci_check.py").read_text(encoding="utf-8")
    assert '"go-cross-check"' in ci
    assert "impl-go/run_crosscheck.py" in ci
    runner = (IMPL_GO / "run_crosscheck.py").read_text(
        encoding="utf-8")
    assert "return 127" in runner  # missing toolchain is a failure
