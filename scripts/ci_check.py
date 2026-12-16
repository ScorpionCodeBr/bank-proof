#!/usr/bin/env python3
"""Single entry point for every BankProof check, local and in CI.

    python3 scripts/ci_check.py              # all steps
    python3 scripts/ci_check.py --list       # show steps, run nothing
    python3 scripts/ci_check.py --skip-build # omit the double build

Steps, in order (fail-fast is deliberately NOT used: a contributor
should see every broken gate in one run, not fix them one push at
a time):

1. secret scan        scripts/secret_scan.py .        (docs/18)
2. schema validation  spec/validate.py                (docs/17)
3. Python test suite  python -m pytest -q             (pyproject)
4. JS cross-check     node impl-js/test.mjs           (round 261)
5. dashboard test     node dashboard/test.mjs         (round 262)
6. reproducible build scripts/reproducible_build.py --check (docs/17)
7. C cross-check      impl-c/run_crosscheck.py        (round 284)
8. Go cross-check     impl-go/run_crosscheck.py       (round 285)

The GitHub Actions workflow (.github/workflows/ci.yml) runs exactly
this script after installing the pinned toolchain, so "green in CI"
and "green locally" mean the same thing. Standard library only.
Exit code: 0 when every selected step passes, 1 when any fails,
2 on usage error. A missing `node` is a failure, not a skip: the
second implementation agreeing with the first is a v0.2 gate, and
silently skipping it would fake that gate. Likewise a missing C
compiler makes step 7 exit 127 (impl-c/run_crosscheck.py) and a
missing Go toolchain makes step 8 exit 127
(impl-go/run_crosscheck.py), never a silent skip. Use --skip-node only for a deliberate partial local
run; CI never passes it.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build_steps(python=sys.executable):
    """Return [(name, argv)] for the full check, in run order."""
    return [
        ("secret-scan", [python, "scripts/secret_scan.py", "."]),
        ("schema-validation", [python, "spec/validate.py"]),
        ("python-tests", [python, "-m", "pytest", "-q"]),
        ("js-cross-check", ["node", "impl-js/test.mjs"]),
        ("dashboard-test", ["node", "dashboard/test.mjs"]),
        ("reproducible-build",
         [python, "scripts/reproducible_build.py", "--check"]),
        ("c-cross-check", [python, "impl-c/run_crosscheck.py"]),
        ("go-cross-check", [python, "impl-go/run_crosscheck.py"]),
    ]


def select_steps(steps, skip_node=False, skip_build=False):
    """Drop steps the caller explicitly opted out of (never in CI)."""
    out = []
    for name, argv in steps:
        if skip_node and argv and argv[0] == "node":
            continue
        if skip_build and name == "reproducible-build":
            continue
        out.append((name, argv))
    return out


def run_steps(steps, runner=None, root=ROOT, check_node=None):
    """Run steps sequentially; return [(name, returncode)].

    `runner(argv, cwd)` defaults to subprocess.run. A missing
    executable is recorded as returncode 127 instead of raising,
    so one absent tool does not hide the remaining results.
    """
    if check_node is None:
        check_node = runner is None
    if runner is None:
        def runner(argv, cwd):
            return subprocess.run(argv, cwd=cwd).returncode
    results = []
    for name, argv in steps:
        print(f"\n=== {name}: {' '.join(argv)}", flush=True)
        if check_node and argv and argv[0] == "node" \
                and shutil.which("node") is None:
            print("node not found on PATH", file=sys.stderr)
            results.append((name, 127))
            continue
        try:
            code = runner(argv, root)
        except FileNotFoundError:
            code = 127
        print(f"--- {name}: exit {code}", flush=True)
        results.append((name, code))
    return results


def summarise(results):
    """Return (exit_code, summary_line) for a run_steps result."""
    failed = [name for name, code in results if code != 0]
    if failed:
        return 1, (f"ci_check: {len(results) - len(failed)}/"
                   f"{len(results)} steps passed; FAILED: "
                   + ", ".join(failed))
    return 0, f"ci_check: all {len(results)} steps passed"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", action="store_true",
                        help="list steps and exit 0")
    parser.add_argument("--skip-node", action="store_true",
                        help="partial local run without the JS checks")
    parser.add_argument("--skip-build", action="store_true",
                        help="omit the reproducible double build")
    args = parser.parse_args(argv)
    steps = select_steps(build_steps(), skip_node=args.skip_node,
                         skip_build=args.skip_build)
    if args.list:
        for name, step_argv in steps:
            print(f"{name}: {' '.join(step_argv)}")
        return 0
    code, line = summarise(run_steps(steps))
    print(f"\n{line}")
    return code


if __name__ == "__main__":
    sys.exit(main())
