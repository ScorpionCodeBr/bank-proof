# 17 — Reproducible builds and pinned dependencies (v0.2)

> **Status: done locally 2026-12-15 (round 270).** The pins and
> the build script below are in the tree and verified by a real
> double-build check on the toolchain named here. CI wiring done
> 2026-12-15 (round 273): `scripts/ci_check.py` is the single
> check entry point (secret scan, schema validation, Python
> tests, JS cross-check, dashboard test, reproducible double
> build) and `.github/workflows/ci.yml` runs it on Python
> 3.10/3.12 with Node 24 and the exact pins below; the workflow
> file is ready locally but its hosted push is blocked by the
> token's missing workflow scope (round 273 log), so until then
> the identical local gate is the enforcement.

A proof system whose own artifacts cannot be rebuilt bit-for-bit
by a stranger is asking for trust it elsewhere refuses. This
document records what is pinned, how to build and verify, and —
as everywhere in this project — the honest limits.

## 17.1 Zero runtime dependencies, both implementations

- **Python** (`src/bankproof/`): standard library only
  (`dataclasses`, `datetime`, `decimal`, `pathlib`, `copy`, `gc`,
  `hashlib`, `importlib`, `json`, `math`, `random`, `struct`).
  `pyproject.toml` now says so explicitly: `dependencies = []`.
  Keep it empty; a verifier that must be auditable end to end
  does not get to import unaudited code.
- **JavaScript** (`impl-js/`, `dashboard/`): `node:` builtins and
  relative files only. `impl-js/package.json` declares
  `"dependencies": {}` and `"private": true` so the zero is
  machine-readable, not just a claim in prose. The `.mjs`
  extension already means ES modules, so no `"type"` field is
  needed or wanted.

The only dependencies left are build-time and test-time, and
those are pinned exactly.

## 17.2 The pins

| What | Pin | Where | Verified |
|---|---|---|---|
| setuptools | `==68.1.2` | `pyproject.toml` `[build-system]` | yes, builds below |
| wheel | `==0.42.0` | `pyproject.toml` `[build-system]` | yes; required, because setuptools 68.1.2 has no vendored `bdist_wheel` |
| pytest | `==9.2.0` | `pyproject.toml` `[project.optional-dependencies] test` | **no** — see limits |
| Node | `24.x` (engines) | `impl-js/package.json` | yes, v24.22.1 |
| Python | `>=3.10` (runtime) | `pyproject.toml` `requires-python` | builds verified on 3.12.3 |

Exact pins are a deliberate trade: reproducibility and auditability
now, freshness only by reviewed change. A floating requirement
(`setuptools>=61`, the previous state) means two builders a month
apart silently use different toolchains and neither can reproduce
the other's artifact. The cost of pinning is real — pinned
versions age, miss fixes, and eventually need bumping — so the
update procedure is part of the design, not an afterthought:

1. Change the pin in `pyproject.toml` (and this table) in the
   same commit, saying why.
2. Re-run `python3 scripts/reproducible_build.py --check` and
   the full test suites on the new toolchain.
3. Record the new artifact hashes wherever the old ones were
   published. Hash changes from a toolchain bump are expected;
   unexplained hash changes are a stop signal.

Node is pinned to the verified major, not to the widest range
that might work. The features used (`BigInt`, `Object.hasOwn`,
`structuredClone`, `node:crypto` Ed25519) suggest Node 18 would
probably run it, but "probably" is not verification: only
v24.22.1 has actually run the suites. Lowering the engines floor
is a CI-matrix decision for after the unfreeze. The dashboard is
a static browser page; its `dashboard/test.mjs` runs under the
same Node pin.

pytest 9.2.0 is the current release at pinning time
(2026-10-27, requires Python >= 3.10, matching
`requires-python`). It is pinned so the first CI run tests a
known version instead of whatever is newest that day. Update
2026-12-15 (round 273): pytest 9.2.0 is now installed in the
development environment and the full suite passes under it
(161 tests, including the parametrised `tests/test_schemas.py`),
so the pin is verified locally; the hosted CI run is the
remaining confirmation.

## 17.3 Building and verifying

```bash
python3 scripts/reproducible_build.py            # wheel + sdist into dist/
python3 scripts/reproducible_build.py --check    # prove reproducibility
```

The script (stdlib only) builds from a clean temporary copy of
the tree — never in place, so `build/` and `*.egg-info` residue
cannot contaminate artifacts — with:

- a fixed `SOURCE_DATE_EPOCH`, default `1767225600`
  (2026-01-01T00:00:00Z, an arbitrary documented constant so
  builds do not depend on git metadata; overridable via
  `--source-date-epoch` or the environment variable);
- `PYTHONHASHSEED=0`, `LC_ALL=C`, `TZ=UTC`;
- a fail-closed toolchain check: if the installed setuptools or
  wheel versions differ from the pins, the script refuses to
  build rather than silently producing a different artifact.
  This is `--no-build-isolation` semantics. Building *with*
  isolation (the `pip` default) instead fetches the pinned
  versions from a package index — convenient, but then the index
  and the network are part of your supply chain, and a version
  pin is not a hash pin. Hash-pinned build requirements
  (`--require-hashes`) are future work, recorded here so the gap
  is visible.

`--check` builds twice from copies whose file mtimes are
perturbed to 2001 and 2031 and whose modes are perturbed within
their class (0644/0755 vs 0640/0750), then compares SHA-256 of
both artifacts and exits nonzero on any difference. It writes
nothing to `dist/`.

### The metadata leaks, and the normalisers

Neither artifact is reproducible exactly as setuptools 68.1.2
emits it:

- The **sdist** leaks source file mtimes into tar entries
  (contents identical, tar metadata different), so two checkouts
  of the same tree produce different `.tar.gz` hashes.
- The **wheel** survives mtime perturbation (`SOURCE_DATE_EPOCH`
  clamps zip timestamps) but leaks the source mode of the
  `LICENSE` file into its zip external attributes: check the
  tree out with mode 0640 instead of 0644 and the wheel hash
  changes, contents untouched. This was found by `--check`
  itself, which perturbs modes as well as mtimes — a check that
  only perturbed mtimes would have declared victory early.

`scripts/reproducible_build.py` therefore rewrites both
artifacts deterministically. Sdist: entries sorted by name,
uid/gid 0, empty uname/gname, every mtime set to
`SOURCE_DATE_EPOCH`, modes normalised to 0644/0755 (the
executable-bit class is preserved, the exact mode is not), no
pax atime/ctime headers, and a gzip header with mtime
`SOURCE_DATE_EPOCH` and no stored filename. Wheel: entry order
and contents untouched (the `RECORD` hashes inside stay valid),
zip timestamps set from `SOURCE_DATE_EPOCH`, external attributes
normalised to 0100644/0100755, extra fields and comments
stripped. Duplicate entries and exotic sdist entry types
(fifos, devices) fail closed instead of being guessed at. Both
normalisers are unit-tested in
`tests/test_reproducible_build.py`; the end-to-end proof is
`--check` itself.

## 17.4 What the artifacts contain

The wheel and sdist contain the Python package, the tests, and
packaging metadata (`pyproject.toml`, `README.md`, `LICENSE`,
generated `setup.cfg`/`egg-info`). They do **not** contain
`impl-js/`, `dashboard/`, `spec/` or `docs/` — those are
distributed as repository source today. That is a pre-existing
packaging fact, recorded here rather than silently inherited;
whether release artifacts should bundle the second implementation
and the schemas is a v0.2 packaging decision still to make.

## 17.5 Honest limits

- **Proven on one toolchain and OS only:** Python 3.12.3,
  setuptools 68.1.2, wheel 0.42.0, Node v24.22.1, Linux x86_64,
  verified 2026-12-15. Other Pythons, other operating systems,
  and other zlib versions (gzip and zip-deflate bytes can differ
  across zlib releases even at the same compression level) are
  unverified until CI exists.
- **The setuptools pin is old** (68.1.2 is a 2023 release,
  chosen because it is the toolchain actually installed and
  verified here, not because it is current). Pinning an old
  toolchain for reproducibility while never bumping it would
  trade one risk for another; the update procedure in 17.2
  exists to be used, and the first post-unfreeze CI wiring is
  the moment to re-pin to then-current versions and re-verify.
- **The pytest pin is verified locally, not yet on hosted CI**
  (17.2, round 273).
- **Version pins are not hash pins.** With build isolation, the
  pinned wheels are fetched from an index on trust. See 17.3.
- **Reproducibility is about the same source tree.** The script
  builds whatever tree it is pointed at, dirty or clean; it
  proves the build adds no nondeterminism, not that the tree is
  the one anyone intended to release. Pair it with a tagged,
  reviewed tree before publishing hashes.
- The build script reads `pyproject.toml` with `tomllib` on
  Python >= 3.11 and a constrained fallback parser on 3.10 that
  handles only the shapes this file uses; if the file grows
  beyond those shapes, the fallback must grow or go.
