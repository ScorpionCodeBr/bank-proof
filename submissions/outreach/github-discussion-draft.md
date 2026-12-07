# Outreach draft (b) — GitHub Discussion for the BankProof repo

**Status: ready to post** as a Discussion in
https://github.com/ScorpionCodeBr/bank-proof (if Discussions are not
enabled on the repo, post this as an issue instead).

---

**Title:** Challenge: prove the Merkle sum-tree theorems in Lean 4 (no `sorry`)

## What this is

BankProof claims that a bank can prove its numbers add up, in
public, continuously. The load-bearing piece of that claim is the
Merkle sum tree over liabilities (docs/04-proof-of-liabilities.md):
the root commits to the total, any depositor can verify inclusion
of her own balance, and the total is binding.

That claim is currently prose + a Python prototype. This challenge
asks for the Lean 4 version: machine-checked theorems, no `sorry`.

## The theorems to prove

Statements and definitions are in
`formal/BankProofChallenge.lean` (self-contained Lean 4, no imports,
no Mathlib — `lean formal/BankProofChallenge.lean` exits 0 with
exactly 9 `sorry` warnings). Full rules in `CHALLENGE.md`. The same
theorems are stated in prose in `paper/paper.md`, Section 5.

1. **`inclusion_soundness`** — a verifying inclusion proof implies
   the account really is a leaf of the committed tree, with that
   balance. The hard one.
2. **`inclusion_completeness`** — every leaf has a verifying
   inclusion proof.
3. **`root_sum_eq_leaf_sum`** — the root's sum equals the sum of the
   leaf balances (Invariant 8: Σ liabilities in the tree = L).
4. **`no_double_counting`** — in a well-formed tree, each account id
   appears exactly once (Invariant 9).
5. **`omission_changes_sum`** — erasing a positive-balance leaf
   strictly decreases the committed sum.
6. **`root_hash_determines_sum`** — equal root hashes imply equal
   sums (binding).
7. **`omission_changes_root`** — erasing a positive leaf changes the
   root hash.

Already proved, not part of the challenge: `snapshot_decidable` —
checking the ratio invariants (CET1 ≥ 4.5%, leverage ≥ 3%, LCR/NSFR
≥ 100%) is decidable by exact arithmetic.

## Rules

- Lean 4, **no `sorry`**, no new axioms beyond the stated
  `HashAssumptions` hypotheses. State any extra assumption
  explicitly; do not hide it in a definition.
- The hash function is abstracted away on purpose: the theorems are
  about the arithmetic of the tree. Collision-resistance is a
  cryptographic assumption, not something Lean proves. Do not claim
  otherwise in your proof.
- One theorem per PR is fine. A PR that proves one theorem and
  clearly states what remains is better than a PR that claims all
  seven and proves none.
- Corrections to the statements are welcome as PRs too — if a
  statement is false or misformulated as written, say so and fix it.
  A counterexample is a result.

## What "done" looks like

All seven theorems proved, `lean formal/BankProofChallenge.lean`
exiting 0 with no `sorry` warnings, and `#print axioms` showing no
`sorryAx` for any of them.

## What this challenge is not

- It is not a claim that BankProof already proves anything about a
  real bank. The system proves *reported* numbers satisfy *stated*
  rules; it cannot prove a bank did not lie at data entry. See
  docs/07-threat-model-and-limits.md.
- It is not a bounty (there is no prize). The reward is a merged PR,
  credit in the repo, and a citable formal proof.
