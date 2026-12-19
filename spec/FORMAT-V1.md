# BankProof format v1 — freeze registry

Status: **frozen as of round 278 (2026-12-15)**. This file is the
registry of every v1 format identifier and the versioning rules that
govern them. `tests/test_format_freeze.py` enforces this registry
mechanically: an identifier that appears in code but not here (or
here but not in code), a schema field that drifts from the verifier,
or a Python/JS field-list divergence fails the test suite. Changing
anything frozen here is a format change and must follow the rules
below — it is never a silent edit.

Synthetic-data prototype: freezing the format means strangers can
implement against it and get identical hashes and verdicts; it does
not claim any real institution publishes in this format.

## The proof object (encoding v1)

- `encoding_version` is the constant `1`
  (`ENCODING_VERSION` in `src/bankproof/merkle.py`; schema `const: 1`).
- `hash_function` is the constant `"SHA-256"` (schema `const`).
- Required fields: `REQUIRED_FIELDS` in `src/bankproof/verify.py`.
- Committed fields (covered by the canonical snapshot hash, hence by
  the bank signature and the chain): `CANONICAL_HASH_FIELDS` in
  `src/bankproof/verify.py`, mirrored byte-for-byte in
  `impl-js/bankproof.mjs`. Canonical form: JSON, keys sorted
  recursively, no whitespace, UTF-8, integers only — a float in a
  committed field has no agreed cross-implementation encoding and is
  rejected, never rounded.
- Schema: `spec/proof-object.schema.json`, top-level
  `additionalProperties: false`. Its `required` set is exactly
  `REQUIRED_FIELDS ∪ CANONICAL_HASH_FIELDS` minus the one optional
  committed block (`reconciliation`, pilot-only; objects without it
  hash exactly as before it existed). The only optional top-level
  fields are: `anchor`, `archivist_receipt`, `bank_signature`,
  `example_inclusion_proof`, `key_revocation_checked_at`, `notes`,
  `reconciliation`, `verdict`. Of these, only `reconciliation` is
  committed; the rest are metadata that must never be trusted as
  committed content (a `verdict` field, in particular, is a claim by
  the publisher, not evidence — verifiers recompute it).

## Identifier registry

Every domain separator / format string in v1. A new one must be
added here in the same change that introduces it, or the freeze test
fails.

| Identifier | Kind | Defined in |
|---|---|---|
| `bankproof-id-v1` | account-id hash domain | `src/bankproof/merkle.py`, `impl-js/bankproof.mjs`, `impl-c/bankproof.c`, `impl-go/bankproof.go` |
| `bankproof-snapshot-v1:` | bank-signature domain (prefix + 32 raw hash bytes) | `src/bankproof/verify.py`, `impl-js/bankproof.mjs` |
| `bankproof-log-entry-v1` | transparency-log leaf domain | `src/bankproof/transparency.py`, `impl-js/transparency.mjs` |
| `bankproof-sth-v1` | signed-tree-head domain | `src/bankproof/transparency.py`, `impl-js/transparency.mjs` |
| `bankproof-mirror-receipt-v1:` | mirror-receipt signing domain | `src/bankproof/transparency.py`, `impl-js/transparency.mjs` |
| `bankproof-pilot-bundle-v1` | exported pilot bundle `format` value | `src/bankproof/pilot.py` |
| `bankproof-auditor-attestation-v1` | auditor attestation `format` value; signing domain adds `:` | `src/bankproof/auditor.py` |
| `bankproof-depositor-receipt-v1` | depositor receipt `format` value | `src/bankproof/depositor.py` |
| `bankproof-depositor-dispute-v1` | depositor dispute `format` value | `src/bankproof/depositor.py` |
| `bankproof-supervisor-report-v1` | supervisor report `format` value (derived view, commits nothing new) | `src/bankproof/supervisor.py` |
| `bankproof-cross-bank-comparison-v1` | cross-bank comparison `format` value (derived view, commits nothing new) | `src/bankproof/crossbank.py` |
| `bankproof-m1-proxy-v1` | daily M1 proxy `format` value (derived view, commits nothing new) | `src/bankproof/m1proxy.py` |
| `bankproof-audit-package-v1` | offline audit-package manifest `format` value (wraps an existing payload + SHA-256 manifest, commits nothing new) | `src/bankproof/audit_package.py` |

## Versioning rules

1. **Any change to committed bytes is a new version.** Adding,
   removing, renaming or re-typing a committed field, changing the
   canonical encoding, a domain separator, or a hash construction
   requires `encoding_version: 2` (and `-v2` identifiers where the
   construction changed). v1 verifiers must keep verifying v1
   objects exactly as frozen here.
2. **No silent extension.** A new top-level field — committed or
   not — requires updating the schema, this registry and the freeze
   test in the same change, with a stated reason. Unknown fields are
   rejected by the schema (`additionalProperties: false`), not
   ignored: silently ignoring a field is how a committed meaning
   gets smuggled past an old verifier.
3. **Unknown version never passes.** A verifier meeting an
   `encoding_version` it does not implement records INCOMPLETE
   ("unsupported encoding_version"), never PASS and never a guessed
   interpretation (`verify.py` does this today; the freeze test
   pins it).
4. **Optional committed blocks** (the `reconciliation` precedent)
   may be added within v1 only if objects without the block hash
   byte-identically to before, the block is schema-strict
   (`additionalProperties: false` inside it), and both
   implementations commit it identically. Anything else is rule 1.
5. **Metadata stays metadata.** Fields outside the canonical hash
   may gain stricter validation within v1, but must never start
   being trusted as committed content without a version bump.
6. **Both implementations or neither.** A format change lands in
   Python and JavaScript together, with cross-check vectors; a
   one-sided change is a bug, publicly.
