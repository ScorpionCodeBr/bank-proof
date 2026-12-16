# impl-go — Go implementation of the encoding v1 core

Round 285 (2026-12-15). The roadmap's v0.2 second-implementation
item names **Rust or Go**; round 261 delivered a full JavaScript
implementation (`impl-js/`) as an interim step and round 284 a
C11 core (`impl-c/`) because no Rust/Go toolchain was present in
that environment. This round obtained a Go toolchain and delivers
the named Go port of the canonical encoding v1 core, so the
roadmap item is now met in its own terms (a Rust port remains
possible future work, not a gate).

## What it is

Dependency-free Go (standard library only; `crypto/sha256`):

- account-id derivation (`bankproof-id-v1`, 16 bytes),
- leaf/node/group/empty hashes (domain-separated, u64 sums,
  overflow and duplicate refs/ids rejected fail-closed),
- Merkle-sum tree build in plain sub-floor mode and Stage 1
  grouped mode (permutation by `H(salt || id)`, groups of 16–31),
- inclusion-proof generation, byte-identical to the Python
  reference,
- the standalone inclusion verifier mirroring
  `src/bankproof/verify.py` (malformed input returns false,
  never panics).

Cross-checked against `vectors.json`, generated from the Python
reference by `generate_go_vectors.py` using exactly the C
implementation's cases and tampers (16 cases — empty, golden
1/2/3/5 pinned to `tests/vectors/merkle-vectors.json`, sub-floor
15, floor 16, group boundaries 17/31/32/33, last-group merge 47,
multi-group 100, non-zero salt, balances near the u64 limit,
zero balances — plus 8 tamper cases asserted to fail in Python
before emission).

## What it is not

Core encoding only: no snapshot verifier, no Basel ratios,
no Ed25519, no transparency log (those remain Python/JS).
Not audited. Synthetic data only — never real bank or customer data,
and nothing here claims any real bank is solvent or insolvent.
No constant-time claim (it hashes public proof data).

## Run it

```sh
python3 impl-go/generate_go_vectors.py   # regenerate vectors.json
python3 impl-go/run_crosscheck.py        # go test, via $GO or PATH
```

`run_crosscheck.py` is step 8 (`go-cross-check`) of
`scripts/ci_check.py`; a missing Go toolchain exits 127 — a
failure, never a silent skip. `GOPROXY=off` and
`GOTOOLCHAIN=local` keep the run offline and pinned to the
`go.mod` language version.
