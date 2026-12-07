# Outreach draft (a) — Lean Zulip post

**DO NOT SEND — draft only.** For the Lean Zulip
(leanprover.zulipchat.com), e.g. the #general stream (or the
#Formal Conjectures stream if the post is about that venue — ask
there first; do not cross-post to several streams).

---

**Subject:** A formalisation challenge: Merkle sum-tree theorems for
public proof of bank solvency (BankProof)

Hi all,

BankProof is an open project to make bank solvency machine-checkable:
balance-sheet invariants (Assets = Liabilities + Equity, Basel III
CET1 / leverage / LCR / NSFR ratios) stated as formal statements,
with liabilities committed by a Merkle sum tree so that anyone can
verify the published total without seeing individual accounts.

Repo: https://github.com/ScorpionCodeBr/bank-proof

The challenge: prove the Merkle sum-tree theorems in Lean 4, with
no `sorry`. The statements are drafted (definitions + theorems) in
the repo — see `formal/BankProof.lean` for the snapshot invariants
and the submission package under `submissions/formal-conjectures/`
for the Merkle statements (`BankProofMerkle.lean` /
`BankProofMerkleDefs.lean`). In short:

1. The root total of a Merkle sum tree equals the sum of its leaf
   balances (completeness of the published total).
2. No double counting: with distinct account IDs, each leaf is
   counted exactly once.
3. Inclusion-verifier soundness: a path that verifies against the
   root total really witnesses membership of that leaf.
4. Inclusion-verifier completeness: every leaf has a verifying path.
5. The snapshot validity check (all invariants at once) is decidable
   by computation.

Two honest notes, so nobody wastes time:

- The hash function is deliberately abstracted away in these
  statements: the binding property of a Merkle tree rests on
  collision-resistance, a cryptographic assumption, not a Lean
  theorem. What is asked for is the arithmetic of the tree.
- These theorems are *provable* (induction on the tree), not open
  conjectures. They are a challenge in the sense of "please help
  prove them", not in the sense of an unsolved problem — and the
  repo says so. A parallel submission to Formal Conjectures is
  being prepared with the statements labelled `API`/`test` for
  exactly that reason, not `research open`.

If you prove one (or all), a PR to the BankProof repo is very
welcome, and the proof can also be linked from the Formal
Conjectures submission via `@[formal_proof]` once that lands.
Questions and corrections to the statements themselves are equally
welcome — a wrong statement is worse than no statement.

Thanks for reading.
