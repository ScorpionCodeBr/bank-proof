# Outreach draft (b) — GitHub Discussion for the BankProof repo

**DO NOT POST — draft only.** To be posted as a Discussion in
https://github.com/ScorpionCodeBr/bank-proof (Discussions must be
enabled on the repo first; if they are not, post this as an issue
with the `challenge` label instead, or enable Discussions in the
repo settings).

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

Statements and definitions are drafted in
`submissions/formal-conjectures/BankProofMerkle.lean` and
`submissions/formal-conjectures/BankProofMerkleDefs.lean`
(also summarised in `formal/BankProof.lean` for the snapshot
invariants):

1. **`total_eq_sum_leaf_balances`** — the root total equals the sum
   of the leaf balances (Invariant 8: Σ liabilities in the tree = L).
2. **`no_double_count`** — with distinct account IDs, each leaf is
   counted exactly once (Invariant 9).
3. **`leaf_balance_le_total`** — no leaf balance exceeds the root total.
4. **`inclusion_verifier_sound`** — a path that verifies against the
   root total really witnesses membership of that leaf.
5. **`inclusion_verifier_complete`** — every leaf has a verifying path.
6. **`no_negative_leaf`** — negative balances are inexpressible
   (balances are natural numbers).
7. **`snapshot_valid_isDecidable`** — checking all invariants at once
   is decidable by computation.

## Rules

- Lean 4, Mathlib-compatible, **no `sorry`**, no new axioms beyond
  the standard Lean ones (`propext`, `Classical.choice`,
  `Quot.sound`). State any extra assumption explicitly; do not hide
  it in a definition.
- The hash function is abstracted away on purpose: the theorems are
  about the arithmetic of the tree. Collision-resistance is a
  cryptographic assumption, not something Lean proves. Do not claim
  otherwise in your proof.
- One theorem per PR is fine. A PR that proves one theorem and
  clearly states what remains is better than a PR that claims all
  seven and proves none.
- Corrections to the statements are welcome as PRs too — if a
  statement is false or misformulated as written, say so and fix it.

## What "done" looks like

All seven theorems proved, `lake build` passing on the Lean code,
and the proofs linked from the Formal Conjectures submission (where
the same statements are filed as `API`/`test`, not as open
conjectures — they are provable, and the repo is honest about that).

## What this challenge is not

- It is not a claim that BankProof already proves anything about a
  real bank. The system proves *reported* numbers satisfy *stated*
  rules; it cannot prove a bank did not lie at data entry. See
  docs/07-threat-model-and-limits.md.
- It is not a bounty (there is no prize). The reward is a merged PR,
  credit in the repo, and a citable formal proof.
