# Outreach draft (c) — GitHub issue for google-deepmind/formal-conjectures

**DO NOT OPEN — draft only.** To be opened as an issue in
https://github.com/google-deepmind/formal-conjectures **only after**
the blockers in `submissions/formal-conjectures/README.md` are
cleared — in particular, only after the BankProof preprint exists on
arXiv and its real ID/URL can be cited. Per CONTRIBUTING.md, the
issue comes before the PR.

---

**Title:** [New statements] Merkle sum-tree theorems for public proof
of bank solvency (BankProof) — folder/category check before PR

## What I plan to contribute

Formalised statements (Lean 4, Mathlib) of the Merkle sum-tree
theorems behind BankProof, an open project for formally verifiable,
real-time proof of bank solvency:

- root total = sum of leaf balances (completeness of the published
  liability total);
- no double counting (distinct account IDs ⇒ each leaf counted once);
- inclusion-verifier soundness and completeness;
- a negative balance is inexpressible (balances are naturals);
- the snapshot validity check (balance-sheet identity + Basel
  CET1/leverage/LCR/NSFR ratios) is decidable by computation.

Definitions would live in `FormalConjecturesForMathlib/` (a
`MerkleSumTree` type with `total`, `leaves`, an inclusion-path
verifier), statements in a `FormalConjectures/` file. Drafts are
prepared locally and will be type-checked with `lake build` before
any PR.

## Source

BankProof — "Formally verifiable, real-time proof of bank solvency",
arXiv preprint: **arXiv ID TBD — to be filled in when the preprint
is posted; this issue will not be opened until the ID and URL are real.**
Project repository: https://github.com/ScorpionCodeBr/bank-proof
(see docs/02-formal-model.md Invariants 1, 8, 9 and
docs/04-proof-of-liabilities.md).

## Questions for the maintainers (please advise before I open the PR)

1. **Folder:** these statements are provable API/test statements,
   not open problems, so `FormalConjectures/Arxiv/` (open problems
   from arXiv only) seems wrong despite the arXiv source. Is
   `FormalConjectures/Other/BankProofMerkle.lean` acceptable, or
   would you prefer a new top-level directory, or a different home?
2. **Category:** I plan to use `@[category API]` for the Merkle
   theorems (basic theory around the new `MerkleSumTree`
   definition) and `@[category test]` for the decidability check —
   explicitly *not* `research open` (the theorems are provable by
   induction, not open conjectures) and *not* `research solved`
   (no Lean proof exists yet). Is that the right call?
3. **Scope:** is Merkle-tree arithmetic in scope for this
   repository at all, or would you consider it too applied /
   elementary and prefer it to live in the BankProof repo (or
   Mathlib) instead? I would rather hear that now than after
   writing the PR.
4. **AMS tags:** I plan on AMS 05 (Combinatorics) + 68 (Computer
   science) for the tree theorems, and 68 + 91 (economics) for the
   decidability statement. Any objection?

## Notes

- The hash function is abstracted away in the statements: the
  binding property rests on collision-resistance, a cryptographic
  assumption, and the statements prove the arithmetic of the tree
  only. This is stated in the file headers.
- The Google CLA will be signed before the PR (checked at
  https://cla.developers.google.com/ first).
- No `sorry`-free proof is claimed yet: per this repo's conventions
  the statements are the contribution, and any proof would be
  linked later via `@[formal_proof]`.
