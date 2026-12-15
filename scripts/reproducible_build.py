#!/usr/bin/env python3
"""Reproducible build for BankProof (wheel + sdist), stdlib only.

Builds from a clean temporary copy of the source tree with a fixed
SOURCE_DATE_EPOCH and the exact build toolchain pinned in
pyproject.toml ([build-system] requires). Fails closed if the
installed toolchain does not match the pins: this script uses
--no-build-isolation semantics, i.e. it builds with what is
installed and refuses to silently build with something else.
(Build isolation would instead fetch the pinned versions from a
package index; see docs/17-reproducible-builds.md.)

Neither artifact is fully reproducible as setuptools 68.1.2
emits it. The sdist leaks source file mtimes into tar entries.
The wheel is reproducible under mtime perturbation
(SOURCE_DATE_EPOCH clamps zip timestamps) but leaks the source
mode of the LICENSE file into its zip external attributes. So
both artifacts are rewritten deterministically here. Sdist:
entries sorted by name, uid/gid 0, empty uname/gname,
mtime = SOURCE_DATE_EPOCH, modes normalised to 0o644/0o755
(executable bit preserved as a class), no pax atime/ctime
headers, gzip header mtime = SOURCE_DATE_EPOCH and no stored
filename. Wheel: entry order and contents untouched (RECORD
hashes stay valid), zip timestamps set from SOURCE_DATE_EPOCH,
external attributes normalised to 0o100644/0o100755, extra
fields and comments stripped.

Usage:
    python3 scripts/reproducible_build.py [--out-dir dist]
    python3 scripts/reproducible_build.py --check

--check builds twice from temporary copies whose file mtimes and
modes are perturbed in opposite directions and fails (exit 1) if
the artifact hashes differ. It writes nothing to --out-dir.

SOURCE_DATE_EPOCH precedence: --source-date-epoch flag, then the
SOURCE_DATE_EPOCH environment variable, then the documented
default constant below (2026-01-01T00:00:00Z, an arbitrary fixed
date chosen so builds do not depend on git metadata).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import zipfile
from importlib import metadata
from pathlib import Path

DEFAULT_SOURCE_DATE_EPOCH = 1767225600  # 2026-01-01T00:00:00Z

EXCLUDE_NAMES = {".git", "__pycache__", ".venv", ".pytest_cache",
                 "build", "dist"}
PIN_RE = re.compile(r"^([A-Za-z0-9_.-]+)==([A-Za-z0-9_.!+-]+)$")


class BuildError(Exception):
    """Fatal, user-facing build problem (fail closed)."""


# ---------------------------------------------------------------- pins

def _fallback_pyproject(text):
    """Constrained parser for Python 3.10 (no tomllib).

    Handles only the shapes this project's pyproject.toml uses:
    string lists for build-system.requires, project.dependencies
    and project.optional-dependencies.*. On Python >= 3.11 the
    real TOML parser is used instead and is authoritative.
    """
    def string_list(section, key):
        sec = re.search(r"(?ms)^\[" + re.escape(section) +
                        r"\]\s*$(.*?)(?=^\[|\Z)", text)
        if not sec:
            return None
        m = re.search(r"(?ms)^" + re.escape(key) +
                      r"\s*=\s*\[(.*?)\]", sec.group(1))
        if not m:
            return None
        return re.findall(r'"([^"]*)"', m.group(1))

    data = {"build-system": {"requires":
                             string_list("build-system", "requires")},
            "project": {"dependencies":
                        string_list("project", "dependencies"),
                        "optional-dependencies": {}}}
    test = string_list("project.optional-dependencies", "test")
    if test is not None:
        data["project"]["optional-dependencies"]["test"] = test
    return data


def read_pyproject(path):
    text = Path(path).read_text(encoding="utf-8")
    try:
        import tomllib
    except ModuleNotFoundError:
        return _fallback_pyproject(text)
    return tomllib.loads(text)


def parse_build_pins(pyproject_path):
    """Return {name: version} from [build-system] requires.

    Every requirement must be an exact == pin; anything else is a
    hard error, because a floating requirement cannot reproduce.
    """
    data = read_pyproject(pyproject_path)
    requires = (data.get("build-system") or {}).get("requires")
    if not requires:
        raise BuildError(f"no [build-system] requires in {pyproject_path}")
    pins = {}
    for req in requires:
        m = PIN_RE.match(req.strip())
        if not m:
            raise BuildError(
                f"build requirement {req!r} is not an exact == pin; "
                "reproducible builds need exact pins "
                "(docs/17-reproducible-builds.md)")
        pins[m.group(1).lower()] = m.group(2)
    return pins


def check_toolchain(pins):
    """Fail closed unless installed versions match the pins exactly."""
    problems = []
    for name, want in sorted(pins.items()):
        try:
            got = metadata.version(name)
        except metadata.PackageNotFoundError:
            problems.append(f"{name}: pinned {want}, not installed")
            continue
        if got != want:
            problems.append(f"{name}: pinned {want}, installed {got}")
    if problems:
        raise BuildError(
            "build toolchain does not match pyproject.toml pins:\n  "
            + "\n  ".join(problems)
            + "\nInstall the pinned versions, or build with build "
              "isolation so the pinned versions are fetched from an "
              "index. Refusing to build with a different toolchain.")


# ------------------------------------------------------- sdist normalise

def normalize_sdist_bytes(data, epoch):
    """Rewrite a .tar.gz deterministically; return the new bytes.

    Same entry contents in, identical bytes out, regardless of the
    input's entry order, mtimes, owners, modes (beyond the
    executable-bit class) or gzip header.
    """
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        members = tar.getmembers()
        contents = {}
        for member in members:
            if member.name in contents:
                raise BuildError(
                    f"duplicate sdist entry {member.name!r}; refusing "
                    "to guess which one wins")
            if member.isfile():
                contents[member.name] = tar.extractfile(member).read()
            elif member.isdir() or member.issym() or member.islnk():
                contents[member.name] = None
            else:
                raise BuildError(
                    f"unsupported sdist entry type for {member.name!r} "
                    f"({member.type!r}); refusing to normalise blindly")

    raw = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=raw,
                       compresslevel=9, mtime=epoch) as gz:
        with tarfile.open(fileobj=gz, mode="w",
                          format=tarfile.PAX_FORMAT) as tar:
            for member in sorted(members, key=lambda m: m.name):
                info = tarfile.TarInfo(member.name)
                info.type = member.type
                info.uid = info.gid = 0
                info.uname = info.gname = ""
                info.mtime = epoch
                info.pax_headers = {}
                if member.isdir():
                    info.mode = 0o755
                    tar.addfile(info)
                elif member.issym() or member.islnk():
                    info.mode = 0o777
                    info.linkname = member.linkname
                    tar.addfile(info)
                else:
                    payload = contents[member.name]
                    info.mode = 0o755 if member.mode & 0o111 else 0o644
                    info.size = len(payload)
                    tar.addfile(info, io.BytesIO(payload))
    return raw.getvalue()


def normalize_wheel_bytes(data, epoch):
    """Rewrite a wheel zip deterministically; return the new bytes.

    Entry order and contents are preserved exactly, so the RECORD
    hashes inside stay valid. Only zip metadata is normalised:
    timestamps from the epoch (clamped to the zip format's 1980
    floor), external attributes to 0o100644/0o100755 by
    executable-bit class (0o40755 for directories), create_system
    pinned to Unix, extra fields and comments stripped.
    """
    date_time = time.gmtime(max(epoch, 315532800))[:6]  # >= 1980-01-01
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as zin:
        names = zin.namelist()
        if len(names) != len(set(names)):
            raise BuildError("duplicate wheel entry; refusing to guess "
                             "which one wins")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED,
                             compresslevel=9) as zout:
            for info in zin.infolist():
                mode = info.external_attr >> 16
                new = zipfile.ZipInfo(info.filename, date_time)
                new.create_system = 3
                new.compress_type = info.compress_type
                if info.is_dir():
                    new.external_attr = (0o40755 << 16) | 0x10
                    zout.writestr(new, b"")
                else:
                    new.external_attr = (
                        (0o100755 if mode & 0o111 else 0o100644) << 16)
                    zout.writestr(new, zin.read(info.filename))
    return out.getvalue()


# ---------------------------------------------------------------- build

def _copy_source(source_dir, dest, out_dir):
    out_resolved = out_dir.resolve() if out_dir else None

    def ignore(dirpath, names):
        skipped = []
        for name in names:
            path = Path(dirpath) / name
            if (name in EXCLUDE_NAMES or name.endswith(".egg-info")
                    or name.endswith(".pyc")
                    or (out_resolved is not None
                        and path.resolve() == out_resolved)):
                skipped.append(name)
        return skipped

    shutil.copytree(source_dir, dest, ignore=ignore)


def _perturb(root, mtime, file_mode, dir_mode):
    for dirpath, dirnames, filenames in os.walk(root, topdown=False):
        for name in filenames:
            path = Path(dirpath) / name
            if not path.is_symlink():
                os.chmod(path, file_mode)
                os.utime(path, (mtime, mtime))
        os.chmod(dirpath, dir_mode)
        os.utime(dirpath, (mtime, mtime))


def _run_setuptools(copy_dir, command, dist_dir, epoch):
    env = dict(os.environ)
    env.update(SOURCE_DATE_EPOCH=str(epoch), PYTHONHASHSEED="0",
               LC_ALL="C", LANG="C", TZ="UTC")
    proc = subprocess.run(
        [sys.executable, "-c", "import setuptools; setuptools.setup()",
         command, "--dist-dir", str(dist_dir)],
        cwd=copy_dir, env=env, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = (proc.stderr or proc.stdout).strip().splitlines()[-15:]
        raise BuildError(f"setuptools {command} failed:\n"
                         + "\n".join(tail))
    artifacts = sorted(p for p in dist_dir.iterdir() if p.is_file())
    if len(artifacts) != 1:
        raise BuildError(
            f"setuptools {command} produced {len(artifacts)} files, "
            "expected exactly 1")
    return artifacts[0]


def build_artifacts(source_dir, out_dir, epoch, perturb=None):
    """Build wheel + normalised sdist into out_dir.

    Returns {filename: sha256_hex}. Each artifact is built from its
    own clean copy so sdist egg-info cannot contaminate the wheel
    or vice versa. perturb=(mtime, file_mode, dir_mode) rewrites
    the copy's metadata before building (used by --check).
    """
    source_dir, out_dir = Path(source_dir), Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for command in ("sdist", "bdist_wheel"):
        with tempfile.TemporaryDirectory(prefix="bankproof-build-") as td:
            copy_dir = Path(td) / "src"
            dist_dir = Path(td) / "dist"
            dist_dir.mkdir()
            _copy_source(source_dir, copy_dir, out_dir)
            if perturb is not None:
                _perturb(copy_dir, *perturb)
            artifact = _run_setuptools(copy_dir, command, dist_dir, epoch)
            payload = artifact.read_bytes()
            if command == "sdist":
                payload = normalize_sdist_bytes(payload, epoch)
            else:
                payload = normalize_wheel_bytes(payload, epoch)
            (out_dir / artifact.name).write_bytes(payload)
            hashes[artifact.name] = hashlib.sha256(payload).hexdigest()
    return hashes


def resolve_epoch(cli_value):
    raw = cli_value
    if raw is None:
        raw = os.environ.get("SOURCE_DATE_EPOCH")
    if raw is None:
        return DEFAULT_SOURCE_DATE_EPOCH
    try:
        epoch = int(raw)
    except (TypeError, ValueError):
        raise BuildError(f"invalid SOURCE_DATE_EPOCH: {raw!r}")
    if epoch < 0:
        raise BuildError(f"SOURCE_DATE_EPOCH must be >= 0, got {epoch}")
    return epoch


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Reproducible BankProof build (wheel + sdist).")
    parser.add_argument("--out-dir", default="dist",
                        help="artifact output directory (default: dist)")
    parser.add_argument("--source-dir",
                        default=str(Path(__file__).resolve().parents[1]),
                        help="source tree (default: repository root)")
    parser.add_argument("--source-date-epoch", default=None,
                        help="override SOURCE_DATE_EPOCH "
                             f"(default {DEFAULT_SOURCE_DATE_EPOCH})")
    parser.add_argument("--check", action="store_true",
                        help="build twice with perturbed mtimes/modes "
                             "and fail if hashes differ")
    args = parser.parse_args(argv)

    try:
        epoch = resolve_epoch(args.source_date_epoch)
        source_dir = Path(args.source_dir)
        pins = parse_build_pins(source_dir / "pyproject.toml")
        check_toolchain(pins)
        toolchain = ", ".join(f"{n}=={v}" for n, v in sorted(pins.items()))
        print(f"python {sys.version.split()[0]}, {toolchain}, "
              f"SOURCE_DATE_EPOCH={epoch}")

        if args.check:
            runs = []
            # Opposite perturbations: old mtimes + plain modes vs
            # future mtimes + tighter modes. Neither flips the
            # executable-bit class the sdist normaliser preserves.
            for label, perturb in (
                    ("A", (978307200, 0o644, 0o755)),    # 2001-01-01
                    ("B", (1924992000, 0o640, 0o750))):  # 2031-01-01
                with tempfile.TemporaryDirectory(
                        prefix="bankproof-check-") as td:
                    hashes = build_artifacts(source_dir, Path(td),
                                             epoch, perturb=perturb)
                runs.append(hashes)
                for name in sorted(hashes):
                    print(f"run {label}: {hashes[name]}  {name}")
            if runs[0] != runs[1]:
                print("REPRODUCIBILITY CHECK FAILED: artifact hashes "
                      "differ between perturbed builds", file=sys.stderr)
                return 1
            print("REPRODUCIBILITY CHECK OK: identical hashes from "
                  "perturbed source copies")
            return 0

        hashes = build_artifacts(source_dir, Path(args.out_dir), epoch)
        for name in sorted(hashes):
            print(f"{hashes[name]}  {name}")
        return 0
    except BuildError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
