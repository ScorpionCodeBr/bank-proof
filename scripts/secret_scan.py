#!/usr/bin/env python3
"""Dependency-free secret scanner for this repository (v0.2 gate).

Usage:
    python3 scripts/secret_scan.py [PATH ...]

With no PATH, scans the current directory tree ("."). Each PATH may
be a file or a directory; directories are walked recursively.
Skipped: .git, __pycache__, node_modules, .venv/venv, caches and build output, symbolic
links, files larger than 2 MiB, and binary files (a NUL byte in the
first 8 KiB, or content that is not valid UTF-8).

Exit codes: 0 = clean, 1 = findings, 2 = usage or I/O error.

Findings are printed one per line as ``path:line: rule-name`` in
deterministic sorted order. The matched secret value is NEVER
printed: a scanner that echoes the secret into CI logs would leak
the very thing it exists to catch. A summary line goes to stderr.

Rules: pem-private-key, github-token, aws-access-key, slack-token,
google-api-key, url-embedded-password, generic-secret-assignment.

Obvious placeholders are not findings: values containing example,
synthetic, dummy, fake, placeholder, changeme, redacted, xxxx or
an angle-bracket placeholder, and values made of one repeated
character. A line containing the marker ``secret-scan: allow`` is
skipped; in review, that marker must be followed by a written
reason on the same line (for example a synthetic test fixture),
and reviewers should treat an unexplained marker as a finding.

This is a tripwire, not a proof: it catches the common credential
shapes below. It does not replace keeping secrets out of the tree
in the first place (docs/18-cybersecurity-gate.md), and a clean
run must never be quoted as "this repository contains no secrets"
without that caveat. Standard library only, like the rest of the
verifier toolchain.
"""
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".pytest_cache", "build", "dist"}  # .venv: quickstart creates it; pip internals are not this repo
MAX_FILE_BYTES = 2 * 1024 * 1024
ALLOW_MARKER = "secret-scan: allow"

_PLACEHOLDER_WORDS = (
    "example", "synthetic", "dummy", "fake", "placeholder",
    "changeme", "redacted", "xxxx",
)

# Each rule: (name, compiled pattern, group holding the secret value
# or None when the whole match is the finding, e.g. a PEM header).
RULES = (
    (
        "pem-private-key",
        re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"),
        None,
    ),
    (
        "github-token",
        re.compile(
            r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}"
            r"|github_pat_[A-Za-z0-9_]{20,})\b"),
        0,
    ),
    (
        "aws-access-key",
        re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        0,
    ),
    (
        "slack-token",
        re.compile(r"\bxox[bpars]-[A-Za-z0-9-]{10,}\b"),
        0,
    ),
    (
        "google-api-key",
        re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
        0,
    ),
    (
        "url-embedded-password",
        re.compile(
            r"\b[a-zA-Z][a-zA-Z0-9+.-]*://[^/\s:@'\"]+"
            r":([^/\s@'\"]+)@[^/\s'\"]+"),
        1,
    ),
    (
        # A credential-named assignment of a quoted literal. The
        # name must stand alone as an identifier (not part of a
        # longer name on either side), so published test-vector
        # constants and JSON fields whose names merely contain a
        # credential word are not flagged; the api-key style
        # names with their own separator are listed explicitly.
        # Known blind spot, accepted to keep false positives near
        # zero: a prefixed name (a database-prefixed password
        # variable) is missed by this rule; the token-format
        # rules above and review are the cover for that shape.
        "generic-secret-assignment",
        re.compile(
            r"(?i)(?<![A-Za-z0-9_])"
            r"(?:api[_-]?key|secret|passwd|password"
            r"|auth[_-]?token|access[_-]?token)"
            r"(?![A-Za-z0-9_])\s*[:=]\s*(['\"])([^'\"]{8,})\1"),
        2,
    ),
)


def _is_placeholder(value):
    """True for values that are obviously not real credentials."""
    lowered = value.lower()
    if any(word in lowered for word in _PLACEHOLDER_WORDS):
        return True
    if "<" in value and ">" in value:
        return True
    stripped = value.strip()
    return bool(stripped) and len(set(stripped)) == 1


def scan_text(text, path):
    """Findings in one file's text: list of (path, line, rule)."""
    findings = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if ALLOW_MARKER in line:
            continue
        for name, pattern, group in RULES:
            for match in pattern.finditer(line):
                value = match.group(group) if group else None
                if value is not None and _is_placeholder(value):
                    continue
                findings.append((str(path), lineno, name))
                break  # one finding per rule per line
    return findings


def _read_text_file(path):
    """File text, or None when the file is skipped as binary/large."""
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return None
        data = path.read_bytes()
    except OSError:
        raise
    if b"\x00" in data[:8192]:
        return None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return None


def _iter_files(root):
    """Files under root (or root itself), deterministic order."""
    if root.is_file():
        yield root
        return
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames
            if d not in SKIP_DIRS
            and not Path(dirpath, d).is_symlink())
        for filename in sorted(filenames):
            candidate = Path(dirpath, filename)
            if not candidate.is_symlink():
                yield candidate


def scan_paths(paths):
    """Scan files/directories; return (findings, files_scanned).

    Raises OSError for a path that does not exist or cannot be
    read; the caller maps that to exit code 2.
    """
    findings = []
    scanned = 0
    for raw in paths:
        root = Path(raw)
        if not root.exists():
            raise OSError(f"no such path: {raw}")
        for candidate in _iter_files(root):
            text = _read_text_file(candidate)
            if text is None:
                continue
            scanned += 1
            findings.extend(scan_text(text, candidate))
    findings = sorted(set(findings))
    return findings, scanned


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if any(arg in ("-h", "--help") for arg in args):
        print(__doc__.strip())
        return 0
    unknown = [arg for arg in args if arg.startswith("-")]
    if unknown:
        print(f"secret-scan: unknown option: {unknown[0]}",
              file=sys.stderr)
        print("usage: python3 scripts/secret_scan.py [PATH ...]",
              file=sys.stderr)
        return 2
    paths = args if args else ["."]
    try:
        findings, scanned = scan_paths(paths)
    except OSError as exc:
        print(f"secret-scan: error: {exc}", file=sys.stderr)
        return 2
    for path, lineno, rule in findings:
        print(f"{path}:{lineno}: {rule}")
    print(
        f"secret-scan: {len(findings)} finding(s) "
        f"in {scanned} file(s) scanned",
        file=sys.stderr)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
