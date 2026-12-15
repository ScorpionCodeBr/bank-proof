"""Tests for reproducible builds + pinned dependencies (v0.2).

Covers the sdist and wheel normalisers in
scripts/reproducible_build.py (same contents, different
tar/gzip/zip metadata -> identical bytes)
and the exact-pin discipline in pyproject.toml. Stdlib only, plain
test functions, no fixtures: runnable under pytest and under the
stub runner used while pytest is unavailable. No full pip build
here (slow); the real double-build check is
`python3 scripts/reproducible_build.py --check`.
"""
import gzip
import importlib.util
import io
import re
import tarfile
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
EPOCH = 1767225600


def load_build_module():
    spec = importlib.util.spec_from_file_location(
        "reproducible_build",
        REPO_ROOT / "scripts" / "reproducible_build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


build = load_build_module()


def make_tar_gz(entries, gzip_mtime):
    """entries: (name, data|None for dir, mtime, uid, uname, mode)."""
    raw = io.BytesIO()
    with gzip.GzipFile(filename="whatever.tar", mode="wb", fileobj=raw,
                       mtime=gzip_mtime) as gz:
        with tarfile.open(fileobj=gz, mode="w",
                          format=tarfile.PAX_FORMAT) as tar:
            for name, data, mtime, uid, uname, mode in entries:
                info = tarfile.TarInfo(name)
                info.mtime = mtime
                info.uid = info.gid = uid
                info.uname = info.gname = uname
                info.mode = mode
                if data is None:
                    info.type = tarfile.DIRTYPE
                    tar.addfile(info)
                else:
                    info.size = len(data)
                    tar.addfile(info, io.BytesIO(data))
    return raw.getvalue()


ENTRIES_A = [
    ("pkg-0.1.0", None, 978307200, 1000, "alice", 0o755),
    ("pkg-0.1.0/b.py", b"print('b')\n", 978307200, 1000, "alice", 0o644),
    ("pkg-0.1.0/a.py", b"print('a')\n", 1000000000, 1000, "alice", 0o640),
    ("pkg-0.1.0/run.sh", b"#!/bin/sh\n", 1000000000, 1000, "alice", 0o755),
]
# Same contents, reversed order, future mtimes, root owner, other modes.
ENTRIES_B = [
    ("pkg-0.1.0/run.sh", b"#!/bin/sh\n", 1924992000, 0, "root", 0o700),
    ("pkg-0.1.0/a.py", b"print('a')\n", 1924992000, 0, "root", 0o600),
    ("pkg-0.1.0/b.py", b"print('b')\n", 1900000000, 0, "root", 0o664),
    ("pkg-0.1.0", None, 1924992000, 0, "root", 0o750),
]


def test_normalize_is_deterministic_across_metadata():
    norm_a = build.normalize_sdist_bytes(make_tar_gz(ENTRIES_A, 111), EPOCH)
    norm_b = build.normalize_sdist_bytes(make_tar_gz(ENTRIES_B, 222), EPOCH)
    assert norm_a == norm_b
    # Idempotent: normalising an already normalised sdist is a no-op.
    assert build.normalize_sdist_bytes(norm_a, EPOCH) == norm_a


def test_normalize_sorts_and_resets_metadata():
    norm = build.normalize_sdist_bytes(make_tar_gz(ENTRIES_B, 222), EPOCH)
    # Gzip header: mtime field (bytes 4-7, little-endian) is the epoch,
    # and no original filename is stored (FLG.FNAME bit clear).
    assert int.from_bytes(norm[4:8], "little") == EPOCH
    assert not norm[3] & 0x08
    with tarfile.open(fileobj=io.BytesIO(norm), mode="r:gz") as tar:
        members = tar.getmembers()
        names = [m.name for m in members]
        assert names == sorted(names)
        for m in members:
            assert m.uid == 0 and m.gid == 0
            assert m.uname == "" and m.gname == ""
            assert m.mtime == EPOCH
            assert m.pax_headers == {}
        modes = {m.name: m.mode for m in members}
        assert modes["pkg-0.1.0"] == 0o755
        assert modes["pkg-0.1.0/a.py"] == 0o644
        assert modes["pkg-0.1.0/b.py"] == 0o644
        # Executable-bit class is preserved, exact mode is not.
        assert modes["pkg-0.1.0/run.sh"] == 0o755
        contents = {m.name: tar.extractfile(m).read()
                    for m in members if m.isfile()}
    assert contents["pkg-0.1.0/a.py"] == b"print('a')\n"


def test_normalize_rejects_duplicates_and_unknown_types():
    dup = ENTRIES_A + [ENTRIES_A[1]]
    try:
        build.normalize_sdist_bytes(make_tar_gz(dup, 111), EPOCH)
    except build.BuildError:
        pass
    else:
        raise AssertionError("duplicate entry was not rejected")

    raw = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=raw,
                       mtime=111) as gz:
        with tarfile.open(fileobj=gz, mode="w") as tar:
            info = tarfile.TarInfo("pkg-0.1.0/pipe")
            info.type = tarfile.FIFOTYPE
            tar.addfile(info)
    try:
        build.normalize_sdist_bytes(raw.getvalue(), EPOCH)
    except build.BuildError:
        pass
    else:
        raise AssertionError("fifo entry was not rejected")


def make_wheel(entries):
    """entries: (name, data, date_time, unix_mode)."""
    raw = io.BytesIO()
    with zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, data, date_time, mode in entries:
            info = zipfile.ZipInfo(name, date_time)
            info.create_system = 3
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = mode << 16
            info.extra = b"UT\x05\x00\x01\x00\x00\x00\x00"  # timestamp extra
            zf.writestr(info, data)
    return raw.getvalue()


def test_normalize_wheel_is_deterministic_across_metadata():
    # Same contents/order; different zip timestamps, file modes
    # (the LICENSE-mode leak setuptools 68.1.2 exhibits) and extras.
    a = make_wheel([
        ("pkg/__init__.py", b"", (2001, 1, 1, 0, 0, 0), 0o100644),
        ("pkg-0.1.0.dist-info/LICENSE", b"MIT\n",
         (2001, 1, 1, 0, 0, 0), 0o100644),
        ("pkg-0.1.0.dist-info/RECORD", b"...\n",
         (2001, 1, 1, 0, 0, 0), 0o100664),
    ])
    b = make_wheel([
        ("pkg/__init__.py", b"", (2031, 1, 1, 0, 0, 0), 0o100640),
        ("pkg-0.1.0.dist-info/LICENSE", b"MIT\n",
         (2031, 1, 1, 0, 0, 0), 0o100600),
        ("pkg-0.1.0.dist-info/RECORD", b"...\n",
         (2031, 1, 1, 0, 0, 0), 0o100644),
    ])
    norm_a = build.normalize_wheel_bytes(a, EPOCH)
    assert norm_a == build.normalize_wheel_bytes(b, EPOCH)
    assert build.normalize_wheel_bytes(norm_a, EPOCH) == norm_a
    with zipfile.ZipFile(io.BytesIO(norm_a)) as zf:
        assert zf.namelist() == ["pkg/__init__.py",
                                 "pkg-0.1.0.dist-info/LICENSE",
                                 "pkg-0.1.0.dist-info/RECORD"]
        for info in zf.infolist():
            assert info.date_time == (2026, 1, 1, 0, 0, 0)
            assert info.external_attr >> 16 == 0o100644
            assert info.extra == b""
        assert zf.read("pkg-0.1.0.dist-info/LICENSE") == b"MIT\n"


def test_pyproject_pins_are_exact_and_runtime_deps_empty():
    data = build.read_pyproject(REPO_ROOT / "pyproject.toml")
    pins = build.parse_build_pins(REPO_ROOT / "pyproject.toml")
    # The verified build toolchain; wheel is needed because
    # setuptools 68.1.2 has no vendored bdist_wheel.
    assert pins == {"setuptools": "68.1.2", "wheel": "0.42.0"}
    assert data["project"]["dependencies"] == []
    test_extra = data["project"]["optional-dependencies"]["test"]
    assert len(test_extra) == 1
    assert re.fullmatch(r"pytest==[0-9][0-9A-Za-z_.!+-]*", test_extra[0]), \
        f"test extra must pin pytest exactly, got {test_extra!r}"


def test_default_epoch_is_the_documented_constant():
    # 2026-01-01T00:00:00Z; changing it changes every artifact hash,
    # so it must be a deliberate, reviewed edit.
    assert build.DEFAULT_SOURCE_DATE_EPOCH == 1767225600
    assert build.resolve_epoch("42") == 42
    try:
        build.resolve_epoch("not-a-number")
    except build.BuildError:
        pass
    else:
        raise AssertionError("invalid epoch was not rejected")
