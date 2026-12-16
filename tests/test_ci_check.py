"""Tests for scripts/ci_check.py step selection and reporting.

These never run the real suite (that would recurse: ci_check runs
pytest, which collects this file). A fake runner records argv and
returns scripted exit codes.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "ci_check", ROOT / "scripts" / "ci_check.py")
ci_check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ci_check)


def test_full_step_list_covers_every_gate():
    names = [name for name, _ in ci_check.build_steps(python="py")]
    assert names == ["secret-scan", "schema-validation",
                     "python-tests", "js-cross-check",
                     "dashboard-test", "reproducible-build",
                     "c-cross-check", "go-cross-check"]


def test_python_steps_use_the_given_interpreter():
    for name, argv in ci_check.build_steps(python="py"):
        if not argv[0] == "node":
            assert argv[0] == "py", name


def test_skip_node_drops_only_node_steps():
    steps = ci_check.select_steps(ci_check.build_steps(),
                                  skip_node=True)
    assert all(argv[0] != "node" for _, argv in steps)
    assert len(steps) == 6


def test_skip_build_drops_only_the_double_build():
    steps = ci_check.select_steps(ci_check.build_steps(),
                                  skip_build=True)
    assert "reproducible-build" not in [n for n, _ in steps]
    assert len(steps) == 7


def test_run_steps_reports_every_step_even_after_failure():
    calls = []

    def fake(argv, cwd):
        calls.append(argv)
        return 1 if "pytest" in argv else 0

    steps = ci_check.build_steps(python="py")
    results = ci_check.run_steps(steps, runner=fake)
    assert len(calls) == len(steps)  # no fail-fast
    code, line = ci_check.summarise(results)
    assert code == 1
    assert "python-tests" in line


def test_all_passing_steps_exit_zero():
    results = ci_check.run_steps(
        ci_check.build_steps(python="py"),
        runner=lambda argv, cwd: 0)
    code, line = ci_check.summarise(results)
    assert code == 0
    assert "all 8 steps passed" in line


def test_missing_executable_is_127_not_a_crash():
    def missing(argv, cwd):
        raise FileNotFoundError(argv[0])

    results = ci_check.run_steps([("x", ["nope"])], runner=missing)
    assert results == [("x", 127)]
    assert ci_check.summarise(results)[0] == 1


def test_list_mode_runs_nothing(capsys):
    assert ci_check.main(["--list"]) == 0
    out = capsys.readouterr().out
    assert "secret-scan" in out
    assert "reproducible-build" in out
