#!/usr/bin/env python3
"""Compile and run the impl-c cross-check (round 284).

    python3 impl-c/run_crosscheck.py

Finds a C compiler ($CC override, else cc, gcc, clang), compiles
impl-c/sha256.c + impl-c/bankproof.c + impl-c/test_bankproof.c
with -std=c11 -O2 -Wall -Wextra -Werror -pedantic into a temporary
directory, runs the test binary and propagates its exit code.
A missing compiler exits 127 with a clear message: like the node
gate in scripts/ci_check.py, a silently skipped cross-check would
fake the gate. Standard library only.
"""
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ["impl-c/sha256.c", "impl-c/bankproof.c",
            "impl-c/test_bankproof.c"]
CFLAGS = ["-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-pedantic"]


def find_compiler(env=None):
    """Return the compiler argv prefix, or None if none is found."""
    env = os.environ if env is None else env
    override = env.get("CC", "").strip()
    if override:
        parts = shlex.split(override)
        if parts and shutil.which(parts[0]):
            return parts
        return None
    for candidate in ("cc", "gcc", "clang"):
        if shutil.which(candidate):
            return [candidate]
    return None


def main():
    compiler = find_compiler()
    if compiler is None:
        print("impl-c cross-check: no C compiler found "
              "(looked for $CC, cc, gcc, clang); "
              "this is a failure, not a skip", file=sys.stderr)
        return 127
    with tempfile.TemporaryDirectory(prefix="bankproof-impl-c-") as tmp:
        binary = str(Path(tmp) / "test_bankproof")
        compile_argv = compiler + CFLAGS + SOURCES + ["-o", binary]
        print("+ " + " ".join(compile_argv), flush=True)
        code = subprocess.run(compile_argv, cwd=ROOT).returncode
        if code != 0:
            print(f"impl-c cross-check: compilation failed "
                  f"(exit {code})", file=sys.stderr)
            return code
        return subprocess.run([binary], cwd=ROOT).returncode


if __name__ == "__main__":
    sys.exit(main())
