# BankProof — second implementation (JavaScript)

Independent reimplementation of canonical encoding v1
(`src/bankproof/merkle.py`), the standalone inclusion verifier,
the canonical snapshot hash, the whole proof-object verifier
`verifySnapshot` (`src/bankproof/verify.py`), the Basel III
ratio checks `checkSnapshotV2` (`impl-js/ratios.mjs`, mirror of
`src/bankproof/ratios.py`), the freshness policy
(`impl-js/freshness.mjs`, mirror of `src/bankproof/freshness.py`)
and the transparency log + archivist (`impl-js/transparency.mjs`,
mirror of `src/bankproof/transparency.py`: RFC 6962-style
append-only log, Ed25519 signed tree heads, inclusion/consistency
proofs, roles, key transparency, mirror history, lint,
archivist), in dependency-free JavaScript for Node 24.x
(verified on v24.22.1; `node:crypto` only; engines pin in
`package.json`, rationale in `docs/17-reproducible-builds.md`). That completes the v0.2 second-implementation
slices; the Rust/Go port remains open.

Roadmap v0.2 asks for a second implementation (Rust or Go) to
cross-check the Python one — same input, same output, same hashes;
disagreement is a bug, publicly. No Rust or Go toolchain was
available in the environment where this was written (2026-12-15), so
this JavaScript version is the interim cross-check. A Rust/Go port
remains open and should reproduce the same vectors.

## Run

```sh
node impl-js/test.mjs
# regenerate the cross-check vectors from the Python reference:
PYTHONPATH=src python3 impl-js/generate_vectors.py
PYTHONPATH=src python3 impl-js/generate_snapshot_vectors.py
PYTHONPATH=src python3 impl-js/generate_ratios_vectors.py
PYTHONPATH=src python3 impl-js/generate_freshness_vectors.py
PYTHONPATH=src python3 impl-js/generate_transparency_vectors.py
```

The test checks, against the Python implementation:

- the golden vectors in `tests/vectors/merkle-vectors.json`;
- 11 generated cases (`vectors-crosscheck.json`): empty, sub-floor
  (15), floor (16), group boundaries (17/31/32/33), multi-group
  (100), and non-zero snapshot salts — root, total, grouping flags,
  tree depth, and the example inclusion proof byte-for-byte;
- the published example proof object
  (`spec/proof-object.example.json`): its inclusion proof verifies
  and its canonical snapshot hash matches Python;
- tampered balance/total/group-sum/sibling-sum all fail;
- `verifySnapshot` vs Python `verify_snapshot` on 28 generated cases
  (`snapshot-crosscheck.json`): PASS with leaves and with group
  roots, INCOMPLETE (no data, missing signature/receipt/anchor),
  FAILED (tampered leaf, totals/root/privacy-floor mismatch, bad
  signature, stale/mismatched receipt) and the key-log cases
  (round 268: valid Ed25519 bank signature verified against the
  key-transparency log, forged/wrong-key/tampered-after-signing
  signatures, unknown/revoked/late-published key, stale/missing
  `key_revocation_checked_at`, malformed evaluation time — all
  FAILED, fail-closed) — verdict and every per-check status agree;
  the published example object is INCOMPLETE in both.
  `signSnapshot` reproduces the Python signature byte-for-byte:
  the signed payload is `bankproof-snapshot-v1:` + the 32 raw
  bytes of the canonical snapshot hash, in both implementations.

- `checkSnapshotV2` vs Python `check_snapshot_v2` on 30 generated
  cases (`ratios-crosscheck.json`): PASS / BUFFER_BREACH / FAIL /
  INCOMPLETE, Brazil credit-IRB parcel floor, Invariant 10b dual
  basis, 30-day minima, and an exact-decimal boundary case (CET1
  exactly 7% of RWA passes; one cent below is BUFFER_BREACH) —
  status, flags, effective/hard minima, floored RWA and every
  per-check pass/fail agree. Amounts are decimal strings parsed to
  BigInt coefficient x 10^exp; binary float amounts are rejected,
  and ratio comparisons cross-multiply exactly instead of dividing.

- the freshness policy vs Python `freshness.py` on 24 generated
  cases (`freshness-crosscheck.json`): 36h/7d boundaries, STALE /
  MISSING inheritance recording in any dependency order, custom
  policies, attestation (7d) and valuation (90d) boundaries, the
  full 3x6 display-label matrix — a SUPERSEDED snapshot displays
  SUPERSEDED, never PASS — and rejection of negative/NaN/boolean
  ages in both implementations.

- the transparency log vs Python `transparency.py`
  (`transparency-crosscheck.json`): RFC 8032 TEST 1, entry hashes,
  STH roots and Ed25519 signatures byte-for-byte over log sizes
  0–9 (Node `node:crypto` Ed25519 from a raw seed via the fixed
  PKCS8/SPKI DER prefixes; deterministic signatures), inclusion
  proofs for sizes 1–9 and all consistency pairs, negative proofs
  (wrong index, flipped sides, truncated/extended, fork),
  role declarations, the key-transparency scenario (a revoked
  `key_id` cannot be re-published/resurrected), snapshot key
  status (stale/future `key_revocation_checked_at` is
  INCOMPLETE), mirror history (a supervisor mirror alone is
  UNVERIFIED), lint findings, and the archivist scenario
  (duplicate/supersession refusals recorded as public events,
  FAIL verdicts published, disputes, access register; the
  archivist passes its key log to the injected verifier, and a
  snapshot accepted with no verifier records INCOMPLETE, never
  PASS) — outputs, verdicts and error names agree.

Verified 2026-12-15: 159/159 checks pass, and the JS tree over the
12,400-account synthetic demo balances reproduces the Python demo
root `7c65ce54…` and total 920,000,000 exactly.

## Differences from the Python API (deliberate)

- Sums/balances are `BigInt` internally (u64); proofs emitted here
  carry sums as decimal strings so values above
  `Number.MAX_SAFE_INTEGER` survive JSON. The verifier accepts
  number | string | bigint.
- `canonicalSnapshotHash` throws on a non-integer or unsafe number
  in a committed field: Python and JS format floats differently
  (`1.0` vs `1`), and no cross-implementation float encoding has
  been agreed. Committed fields are integers/strings/booleans in
  the current format, so this does not bite today; it must be
  resolved before any float field joins the canonical hash.
- Account-ref ordering compares by code point, matching Python
  `str` ordering (JS `<` compares UTF-16 code units and would
  diverge outside the BMP).
- `verifySnapshot` integer fields must be safe integers: a boolean
  or unsafe number is malformed here, where Python's
  `isinstance(True, int)` would pass. If the canonical hash cannot
  be computed in JS (float field), the receipt check is
  `incomplete` with that reason, never a guessed comparison.
- Transparency timestamps/indexes must be safe integers here
  (Python accepts up to 2^64); error objects carry the Python
  exception names (`ValueError`/`KeyError`/`IndexError`).
  `ed25519Sign` throws if a supplied public key does not match
  the seed, where Python would produce a signature verifying
  under neither key.

## Honest limits

Same as the Python prototype: this checks structure and arithmetic,
not input honesty or completeness; the bank signature in
`verifySnapshot` is cryptographically verified only when a key log
is supplied (`opts.keyLog`) — without one it is presence/structure
only and revocation is `not_checked`, both stated in the result;
the supplied key log is trusted as presented (its distribution/
anchoring is not verified here); mirror receipt signatures are
verified only when a `MirrorKeyRegistry` is supplied to
`checkHistoryStatus` (round 269) — without one, history VERIFIED
trusts the receipt fields as presented and says so; synthetic
data only — do not use this for a real bank.
All v0.2 second-implementation slices are now ported; a Rust/Go
port reproducing the same vectors remains open.
