#!/usr/bin/env python3
"""Run the Go cross-check (impl-go/), ci_check step 8 (round 285).

    python3 impl-go/run_crosscheck.py

Finds the Go toolchain via $GO, else `go` on PATH, compiles and
runs `go test ./...` inside impl-go/ (standard library only, no
network: GOPROXY=off, GOTOOLCHAIN=local so the pinned go.mod
version never triggers a download). A missing Go toolchain exits
127 — a failure, not a silent skip, like the node and C gates in
scripts/ci_check.py.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    go = os.environ.get("GO") or shutil.which("go")
    if not go or not Path(go).exists():
        print("go toolchain not found (set $GO or put go on PATH); "
              "the Go cross-check is a v0.2 gate and is never "
              "silently skipped", file=sys.stderr)
        return 127
    env = dict(os.environ, GOPROXY="off", GOTOOLCHAIN="local",
               GOFLAGS="-mod=mod")
    with tempfile.TemporaryDirectory() as cache:
        env.setdefault("GOCACHE", str(Path(cache) / "build"))
        proc = subprocess.run([go, "test", "-v", "./..."], cwd=HERE,
                              env=env)
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
