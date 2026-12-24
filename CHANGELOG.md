# Changelog

All notable changes to BankProof are recorded here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow the roadmap milestones in `ROADMAP.md`. A version
number here versions the specification and reference implementation
in this repository — it is not a claim that any bank, supervisor or
auditor has adopted BankProof, and nothing here is production
software for judging a real bank.

## [1.0.4] — 2026-12-24

- impl-c: duplicate detection in `bp_tree_build` is now an
  adjacent scan after the canonical sort (was pairwise O(n^2)),
  and `bp_tree_proof` binary-searches the (id, ref)-sorted
  leaves by the derived account id (was a linear ref scan).
  Build at 40,000 leaves: ~4.0 s -> ~0.16 s CPU; proof at
  40,000 leaves: ~150 us -> ~2 us CPU. Verdicts, roots, totals
  and proof bytes unchanged (differential oracle, round 329).
  No proof-format change.

## [1.0.3] — 2026-12-18

Response-time round 328 (synthetic data only, shared-VM CPU times).
No proof format change: same verdicts, rejections, roots and
exceptions.

### Fixed

- `volunteer_run` was quadratic: it rebuilt the whole day's
  Merkle-sum tree and re-verified the auditor attestation for every
  volunteer. 500 volunteers over 502 leaves cost 7.179 s of CPU;
  32,000 over 32,002 extrapolated to about 3.5 h. Day-level inputs
  are now shared once, lazily, while each volunteer's inclusion
  proof is still recomputed against the published root and total:
  500/502 now 0.068 s (~106x), 32,000/32,002 measured 5.478 s,
  ~0.17 ms per volunteer flat in leaf count. Equivalence is pinned
  against the pre-fix loop rebuilt from the unchanged public
  `issue_receipt`/`verify_receipt` (96 seeded/ordered cases plus
  named adversarial cases, exact dict and exception equality, and
  structural counters: one tree build, one attestation check,
  exactly v proofs). A lone depositor's standalone check is not
  cheaper; the docstrings say so.

### Measured, with honest limits

- The C implementation was measured for the first time and is
  quadratic: `bp_tree_build` 0.070 / 0.310 / 1.171 / 4.271 s of CPU
  at 5k / 10k / 20k / 40k leaves — about 10x slower than pure
  Python at 40k on identical inputs (roots byte-identical), 1M
  leaves extrapolating to ~45 min against Python's measured 17.5 s.
  Causes named with ready fix designs in the round log: pairwise
  duplicate detection, and a linear ref scan in `bp_tree_proof`.
  "Compiled" does not mean faster here above ~5k leaves. The C fix
  is a named queue slice, not done silently in this round.
- Go still unmeasured (no toolchain on the measurement VM); 10M
  leaves unmeasured; still no declared size caps (linear, not
  bounded — a cap is a format decision).

## [1.0.2] — 2026-12-18

First systematic response-time and hostile-cost measurement
(round 327; synthetic data only, shared-VM CPU times). No proof
format change: same verdicts, rejections and roots.

### Fixed

- Denial of service in the snapshot verifier (Python and JS): the
  expected group count was computed by materialising the group
  partition of the leaf count an untrusted object merely declared.
  160M declared leaves with one group root supplied burned ~3 s of
  CPU, and 10**12 got the Python process OOM-killed. Counting is
  now O(1) arithmetic, proven equal to the partition length by
  brute force (n=0..1999, four group sizes), with the same FAILED
  verdict at every scale.
- The JS permutation sort hashed twice per comparison (n log n
  SHA-256s): a 100k-leaf build went from 14.1 s to 3.7 s of CPU,
  roots byte-identical before/after.
- A 5,000-digit JSON integer crashed the CLI with a traceback
  instead of the documented input error (now exit 2).

### Measured, with honest limits

- Depositor inclusion-proof verification against a 1,000,000-leaf
  tree: 150 µs of CPU, 2,517-byte proof. Tree build (pure Python):
  5.5 ms / 87 ms / 1.43 s / 17.5 s of CPU at 1k / 10k / 100k / 1M
  leaves. Snapshot verification from group roots is ~32x cheaper
  than from leaves at 100k.
- Still no declared cap on CLI file size, bundle publications,
  proof depth without a leaf count, or field sizes — linear, not
  bounded; a cap is a format decision, recorded, not silently
  patched. The emulated volunteer run rebuilds the tree per
  volunteer (quadratic, measured, queued). C/Go and 10M leaves not
  measured. Post-v1.0 limits unchanged: no real bank, package not
  sent, ScorpionCodeBr / The BankProof Contributors.

## [1.0.1] — 2026-12-17

Total-correction adversarial pass. Every defect below verified
PASS/True before the fix and has a regression test
(`tests/test_correction_2026_12_17.py`); Python and JavaScript stay
in agreement, and the inclusion fixes are mirrored in C and Go.

### Fixed

- Grouped inclusion proof: the asserted `group_sum` could be smaller
  than the depositor's own balance (grouped negative-balance
  cancellation), groups could be oversized or full of duplicate leaf
  hashes, and grouped/plain shape was not checked against
  `leaf_count`. All rejected now. Honest limit remains: within a
  group, only depositors who check can detect a sum that omits
  others — completeness still needs coverage, not arithmetic.
- `liabilities_leaf_count` was not reconciled with the supplied leaf
  list, and one group root could stand for a million claimed leaves;
  group-root count, types and uniqueness are now strict.
- An unbound or replayed anchor, absurd unsigned coverage, and an
  all-zero bank signature with no key log could all reach PASS.
  Anchors must name the canonical snapshot hash, coverage is bounded
  by the commitment, and a signature that cannot be cryptographically
  checked caps the verdict at INCOMPLETE.
- Ed25519 (Python): non-canonical point encodings and small-order
  public keys / R rejected (identity key verified any message).
- Personal-name occurrences removed from the published tree
  (anonymous authorship, ScorpionCodeBr); broken README link to an
  unpublished deliberation removed; demo prints the real version.

Post-v1.0 limits unchanged: emulated forms, engagement package not
sent, no real bank, real-person acts never invented.

## [1.0.0] — 2026-12-15

The v1.0 denominator ("só nós e código": everything closable in
code, documentation and labelled emulation; external actors are
post-v1.0 limits, never gates) is closed: v0.1 20/20, v0.2 30/30,
v0.3 25/25, v1.0 25/25.

### Added

- Frozen proof-object format v1 (`spec/FORMAT-V1.md`, round 278)
  with mechanical drift tests.
- Supervisor-facing continuous Pillar 3 report form, emulated
  (`src/bankproof/supervisor.py`, `docs/20`, round 279); CC1/CC2,
  OV1, LIQ detail and Pillar 2 listed NOT PUBLISHED, never invented.
- Cross-bank comparison form and dashboard rendering, emulated, no
  ranking or composite score (`docs/21`, rounds 280/286).
- Daily verifiable M1 proxy form with explicit coverage honesty —
  PARTIAL is never a system total, and it is not BCB M1
  (`docs/22`, round 281).
- Multilingual READMEs (EN, PT-BR, ES, FR) with glossary and parity
  tests (`docs/23`, round 282); technical docs remain
  English-canonical.
- Formal-engagement package for Basel/BCB continuous Pillar 3
  disclosure, prepared and **not sent** (`docs/24`, round 283).
- Third and fourth implementations of the canonical encoding core
  (C11 round 284, Go round 285), cross-checked against Python and
  JavaScript in `scripts/ci_check.py`.
- Adopter verifier CLI: `python -m bankproof verify <file.json>`
  re-verifies a proof object or pilot bundle from the file alone
  (exit 0 PASS, 1 FAILED/INCOMPLETE, 2 usage/input error).
- Conformance kit (`docs/25`, `spec/conformance-vectors.json`):
  pinned artefacts and mechanical rules for claiming format v1
  conformance.

### Honest limits at 1.0.0 (post-v1.0, not gates)

- No real bank publishes BankProof proofs; the pilot, auditor,
  depositor flow, supervisor report, cross-bank comparison and M1
  proxy are emulated forms over synthetic data.
- The formal-engagement package has not been sent; any reply,
  acceptance or silence from the Basel Committee, the BCB or any
  supervisor is outside this repository's control.
- Paper submission (arXiv) still needs real-person acts — an
  endorser and CLA/author decisions under the anonymous authorship
  (ScorpionCodeBr / The BankProof Contributors); none is invented.
- CC1/CC2/OV1/LIQ detail cannot be published until a future format
  version carries their inputs; format v1 is frozen.
- Full translation of `docs/` beyond the READMEs and glossary is
  ongoing, community-paced work.

## [0.3.0] — 2026-12-15

Emulated pilot: daily signed publication, SPI/M1 reconciliation
loop with published breaks and suspense (round 274), JS stranger
verification of the exported bundle (275), emulated auditor
co-sign/dispute and publish-what-broke report (276), depositor
inclusion-proof flow and dispute adjudication (277). Real
institutions, real depositors and a real auditor remain deployment
limits.

## [0.2.0] — 2026-12-15

Checkable by strangers: hardened Python verifier with exact
`Decimal` arithmetic, golden vectors and property tests; JavaScript
second implementation cross-checked byte-for-byte (rounds 261–271);
machine-readable schemas with dependency-free validator (264);
static demo dashboard (262); reproducible builds and pinned
dependencies (270); cybersecurity gate design and secret scanner
(272); CI check entry point (273). Lean was removed on 2026-12-10 —
see `CHALLENGE.md`.

## [0.1.0] — 2026-12-06

Specification and prototype: vision, formal model, Basel III
mapping, threat model, proof-of-liabilities/assets design, Python
reference implementation on synthetic data, MIT licence (code) and
CC0 (docs).
