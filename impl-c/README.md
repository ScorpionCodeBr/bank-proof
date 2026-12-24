# BankProof — third implementation (C11, encoding core)

Independent reimplementation of canonical encoding v1
(`src/bankproof/merkle.py`) and the standalone inclusion verifier
(`src/bankproof/verify.py` `verify_inclusion`), in dependency-free
C11 (round 284, 2026-12-15). It cross-checks the Python reference
and the JavaScript second implementation (`impl-js/`): same input,
same hashes, same proofs, same verdicts; disagreement is a bug,
publicly.

Roadmap v0.2 asks for a second implementation (Rust or Go). The
JavaScript version (round 261) was the interim cross-check because
no Rust or Go toolchain was available in the environment where it
was written; that is still true here — `gcc`/`cc` is available,
`rustc`/`go` are not. This C version is therefore an **additional
compiled-language cross-check**, not the Rust/Go port. (Update,
round 285: the Go port now exists in `impl-go/`, reproducing the
same vectors; a Rust port remains possible future work.)

## What is here

- `sha256.h` / `sha256.c` — own SHA-256 implementation from
  FIPS 180-4, streaming API (init/update/final) plus a one-shot
  helper. No external dependencies, no OpenSSL.
- `bankproof.h` / `bankproof.c` — canonical encoding v1 core:
  account-id derivation (`bankproof-id-v1`), leaf/node/group/empty
  hashes with u64 overflow rejected fail-closed, Merkle-sum tree
  build (plain sub-floor mode below 16 accounts; Stage 1
  k-anonymity grouping at/above it, last group 16–31), inclusion
  proof generation, and the standalone `bp_verify_inclusion`.
  Duplicate refs/ids and total overflow are rejected. Ownership
  rules are documented in `bankproof.h`.
- `generate_c_vectors.py` — regenerates `vectors.h` from the
  Python reference (16 cases: empty, golden 1/2/3/5 pinned to
  `tests/vectors/merkle-vectors.json`, sub-floor 15, floor 16,
  group boundaries 17/31/32/33, last-group merge 47, multi-group
  100, non-zero salt, balances near the u64 limit, zero balances;
  8 tamper cases asserted to fail in Python before emission).
  Re-running is byte-identical.
- `test_bankproof.c` — SHA-256 known-answer tests (FIPS 180-4
  examples, incl. 1,000,000 × `a` streamed), every vector case
  (root/total/grouped/k-anonymity match; generated proof matches
  the Python proof byte-for-byte; both proofs verify), tamper
  rejections, and overflow/duplicate/malformed rejections.
- `run_crosscheck.py` — finds a compiler (`$CC`, else `cc`/`gcc`/
  `clang`), compiles with `-std=c11 -O2 -Wall -Wextra -Werror
  -pedantic` to a temporary binary and runs it. A missing compiler
  exits 127: a failure, not a silent skip. Wired into
  `scripts/ci_check.py` as step 7 (`c-cross-check`).

## Run

```sh
python3 impl-c/run_crosscheck.py
# or by hand:
cc -std=c11 -O2 -Wall -Wextra -Werror -pedantic \
   impl-c/sha256.c impl-c/bankproof.c impl-c/test_bankproof.c \
   -o /tmp/test_bankproof && /tmp/test_bankproof
# regenerate the cross-check vectors from the Python reference:
python3 impl-c/generate_c_vectors.py
```

Verified 2026-12-15: 272/272 checks pass with the system `cc`
(gcc). The test binary prints `impl-c: N/N checks passed` and
exits 0/1.

## What is NOT here (honest limits)

- **Core encoding only.** No whole proof-object (snapshot)
  verifier, no Basel ratio checks, no Ed25519 signatures, no
  freshness policy, no transparency log or archivist — those
  remain Python/JS. This proves the encoding core agrees across
  implementations (Python, JS, C, and Go since round 285); it
  does not re-verify whole snapshots.
- **The Go port landed in round 285** (`impl-go/`); Rust remains
  unported. C was chosen because a C compiler existed in this
  environment and no Rust/Go toolchain did at the time; that was
  an environment fact, not a claim that C discharged the
  roadmap item (the Go port does, round 285).
- **Not audited.** The SHA-256 and the tree code are prototype
  implementations written for cross-checking. No constant-time
  claim is made or needed for hashing public proof data; do not
  reuse this code for secret material without independent review.
- `bp_tree_build` is not thread-safe against concurrent builds
  (the permutation sort uses a file-scope comparator base; C11
  `qsort` has no context pointer). Acceptable for a prototype
  cross-check; would need revisiting in a production port.
  (Duplicate detection was O(n^2) until round 329; it is now an
  adjacent scan after the canonical sort, and `bp_tree_proof`
  binary-searches the sorted leaves — see the round-329 log.)
- Same limits as the Python prototype: this checks structure and
  arithmetic, not input honesty or completeness; synthetic data
  only — do not use this for a real bank. Anonymous/pseudonymous
  authorship: ScorpionCodeBr / The BankProof Contributors.
