"""Mechanical tests for impl-c/, the C11 encoding-core cross-check
(round 284).

These never compile C (that is scripts/ci_check.py step 7,
impl-c/run_crosscheck.py): they pin that the impl-c files exist,
that the checked-in vectors.h still matches what the Python
reference generates (roots recomputed here, header byte-identical
to the generator's render), and that the honest limits — Rust/Go
port still open, not audited, core only — cannot be silently
dropped from impl-c/README.md.

Mutation check (by construction): editing a root in vectors.h
fails test_vectors_header_matches_generator_render; changing a
case balance in the generator without regenerating fails the same
test; deleting the "Rust/Go port remains open" or "Not audited"
lines fails test_readme_states_honest_limits.
"""
import importlib.util
from pathlib import Path

from bankproof.merkle import MerkleSumTree

ROOT = Path(__file__).resolve().parent.parent
IMPL_C = ROOT / "impl-c"

_spec = importlib.util.spec_from_file_location(
    "generate_c_vectors", IMPL_C / "generate_c_vectors.py")
generate_c_vectors = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(generate_c_vectors)


def test_impl_c_files_exist():
    for name in ("sha256.h", "sha256.c", "bankproof.h", "bankproof.c",
                 "generate_c_vectors.py", "vectors.h",
                 "test_bankproof.c", "run_crosscheck.py", "README.md"):
        assert (IMPL_C / name).is_file(), f"missing impl-c/{name}"


def test_vectors_roots_match_python_recomputation():
    header = (IMPL_C / "vectors.h").read_text(encoding="utf-8")
    assert len(generate_c_vectors.CASES) == 16
    for case in generate_c_vectors.CASES:
        tree = MerkleSumTree(case["balances"],
                             snapshot_salt=case["salt"])
        assert tree.root_hex in header, case["name"]
        assert f'"{case["name"]}"' in header, case["name"]


def test_vectors_header_matches_generator_render():
    header = (IMPL_C / "vectors.h").read_text(encoding="utf-8")
    assert header == generate_c_vectors.render_vectors_h()


def test_readme_states_honest_limits():
    text = (IMPL_C / "README.md").read_text(encoding="utf-8")
    assert "Rust/Go port remains open" in text
    assert "Not audited" in text
    assert "Core encoding only" in text
    assert "no Ed25519" in text
    assert "synthetic data" in text


def test_ci_check_wires_c_crosscheck():
    ci = (ROOT / "scripts/ci_check.py").read_text(encoding="utf-8")
    assert '"c-cross-check"' in ci
    assert "impl-c/run_crosscheck.py" in ci
    runner = (IMPL_C / "run_crosscheck.py").read_text(encoding="utf-8")
    assert "return 127" in runner  # missing compiler is a failure
