# The BankProof Challenge

**Prove the Merkle sum tree. Win the argument that a bank's published
liabilities are complete.**

BankProof claims a bank can publish a *proof object* — a snapshot of
its balance sheet whose numbers anyone can check mechanically, and
whose total liabilities are committed by a Merkle sum tree. The ratio
checks (CET1 ≥ 4.5%, leverage ≥ 3%, LCR/NSFR ≥ 100%) are **not** the
challenge: they are decidable by exact arithmetic, and
`snapshot_decidable` in `formal/BankProofChallenge.lean` already proves
that.

The challenge is the tree. If the root commits to a total, does that
total really equal the sum of every liability, with no account omitted,
no account counted twice, and no fake negative balance cancelling a
real one? That is a theorem — or it is false, and finding a
counterexample is a result in itself.

## The theorems

All statements live in [`formal/BankProofChallenge.lean`](formal/BankProofChallenge.lean),
self-contained Lean 4, no imports, no Mathlib. It elaborates with plain
`lean` (tested with Lean 4.15.0): `lean formal/BankProofChallenge.lean`
exits 0, with exactly 9 `sorry` warnings — the challenge.

| # | Lean theorem | Paper | What it says |
|---|---|---|---|
| 1 | `inclusion_soundness` | Thm 2 | A verifying inclusion proof implies the account really is a leaf of the committed tree, with that balance. The hard one. |
| 2 | `inclusion_completeness` | Thm 3 | Every leaf has a verifying inclusion proof. |
| 3 | `root_sum_eq_leaf_sum` | Thm 1 | The root's sum equals Σ leaf balances (Invariant 8). Warm-up. |
| 4 | `no_double_counting` | Thm 4 | In a well-formed tree, each account id appears exactly once. |
| 5 | `omission_changes_sum` | Thm 4 | Erasing a positive-balance leaf strictly decreases the committed sum. |
| 6 | `root_hash_determines_sum` | Thm 4 | Equal root hashes imply equal sums (binding). |
| 7 | `omission_changes_root` | Thm 4 | Erasing a positive leaf changes the root hash. |
| — | `snapshot_decidable` | Prop 1 | **Already proved.** Snapshot validity is decidable by computation. |

Two helper lemmas (`foldPath_append`, `foldPath_snoc`) are also left
open to guide solvers. The paper stating the same theorems in prose is
[`paper/paper.md`](paper/paper.md) (Section 5, Theorems 1–5).

## Ground rules

- **Balances are `ℕ` (minor units), never negative.** This matches the
  Python prototype and blocks the "fake negative cancels a real
  liability" attack by construction.
- **The hash is abstract.** The file takes hash functions as parameters
  with an explicit `HashAssumptions` hypothesis (leaf/node injectivity,
  disjoint ranges). A real hash gives these only computationally, never
  unconditionally — no theorem here claims SHA-256 is collision-free.
  The theorems prove the *construction* sound given the hash
  assumption.
- **No weakening without saying so.** Do not change a theorem statement
  to make it trivial. If you believe a statement is false as written,
  prove the counterexample and open an issue — that counts as a result.
- **A solution is complete when:** every `sorry` in the file is gone,
  `lean formal/BankProofChallenge.lean` exits 0 with no `sorry`
  warnings, and `#print axioms` for each theorem shows no `sorryAx`
  and no axioms beyond the stated `HashAssumptions` hypotheses.

## How to take part

1. Fork [ScorpionCodeBr/bank-proof](https://github.com/ScorpionCodeBr/bank-proof).
2. Prove one theorem (or one helper lemma) — a single-theorem PR is
   welcome; you do not have to solve everything.
3. Open a pull request. State which theorem(s) you proved and paste
   the `#print axioms` output for them.
4. Discuss in the [Lean Zulip](https://leanprover.zulipchat.com) or in
   this repo's Discussions.

There is no prize money — the reward is a proved theorem in a public
project and credit in the repo. If a solution is accepted, it is
credited by name in `formal/BankProofChallenge.lean` and in the paper.

## Where this leads

- The same theorems, in Formal Conjectures format, are drafted in
  [`submissions/formal-conjectures/`](submissions/formal-conjectures/)
  (not yet submitted — it awaits the arXiv preprint).
- The same theorems, as a formalisation of a published paper, are
  drafted for DeepMind's Formal Papers in
  [`submissions/formal-papers/`](submissions/formal-papers/) (also
  awaiting the preprint, plus a 0-`sorry` formalisation).
- The preprint itself is drafted in [`paper/`](paper/) — see
  [`paper/SUBMISSION.md`](paper/SUBMISSION.md) for what is still
  missing (named corresponding author, endorser, licence choice).

## Note on `formal/BankProof.lean`

The original v0.1 sketch in `formal/BankProof.lean` states the
invariants over `Rat` and does **not** elaborate under plain core Lean
4.15.0 (its `Rat` arithmetic needs Mathlib/Batteries instances). The
challenge file deliberately uses `ℕ` and no imports so anyone can
check it with a bare Lean install. A `Rat`/Mathlib version of the
challenge is a legitimate extension — open an issue first if you want
to build it.
