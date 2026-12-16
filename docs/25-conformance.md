# Conformance — claiming BankProof format v1

BankProof v1.0 is "a standard others can adopt" (ROADMAP). A standard
needs a mechanical answer to "does my implementation conform?" that
does not depend on trusting this repository's authors. This document
is that answer.

## The kit

Everything needed is in this repository, pinned byte-for-byte by
`spec/conformance-vectors.json` (SHA-256 of each artefact):

| Artefact | Role |
|---|---|
| `spec/FORMAT-V1.md` | Frozen v1 identifier registry and versioning rules |
| `spec/proof-object.schema.json` | Strict proof-object schema (encoding v1) |
| `spec/balance-sheet.schema.json` | Balance-sheet subset schema |
| `spec/proof-object.example.json` | Published synthetic example |
| `tests/vectors/merkle-vectors.json` | Golden Merkle-sum vectors |

If a pinned file changes, its hash in the manifest changes in the
same commit, and the change is a format event under the FORMAT-V1
versioning rules — never a silent edit. `tests/test_conformance.py`
recomputes every hash and fails on drift.

## The rules

An implementation claiming BankProof format v1 conformance must:

1. Reproduce every golden vector and the example's
   `canonical_snapshot_hash` exactly (same input, same bytes, same
   hashes — disagreement is a bug, publicly).
2. Never verify PASS for an unknown `encoding_version` or
   `hash_function`.
3. Return INCOMPLETE — never PASS — when a required check cannot be
   performed (missing signature, receipt, anchor, or no leaf list /
   group roots to recompute the root from). The published example
   ships without those and must verify INCOMPLETE as shipped.
4. Return FAILED, with the failures named, when any check positively
   fails (totals differ, root does not recompute, signature forged,
   revoked key, broken chain).
5. Recompute the verdict; the publisher's `verdict` field is
   untrusted metadata and must never be echoed.

Reference entry points a stranger can run today, from a file alone:

```bash
python -m bankproof verify proof-object.json   # exit 0 PASS, 1 FAILED/INCOMPLETE, 2 usage/input error
python -m bankproof verify bundle.json --json  # bankproof-pilot-bundle-v1
python3 spec/validate.py                       # schema validation, no dependencies
```

Four independent implementations already cross-check each other in
this repository — Python (`src/bankproof/`), JavaScript
(`impl-js/`), Go (`impl-go/`, canonical encoding core) and C11
(`impl-c/`, canonical encoding core) — wired into
`scripts/ci_check.py`. They are evidence the format is implementable
from the specification, not a certification of any of them.

## Honest limits

Conformance is about bytes and arithmetic. It says nothing about
whether a bank's inputs were honest, whether accounts were omitted
from a list nobody checked, or whether any real bank is solvent.
No bank, supervisor or auditor has adopted this format; adoption,
acceptance and replies from Basel/BCB or any supervisor are
post-v1.0 limits, not gates this document can close. See
`docs/07-threat-model-and-limits.md` and
`docs/24-formal-engagement.md` (package prepared, not sent).
