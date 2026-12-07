/-
Copyright 2026 The Formal Conjectures Authors.
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at
    https://www.apache.org/licenses/LICENSE-2.0
Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-/

module

public import FormalConjecturesUtil

/-!
# BankProof Merkle sum-tree theorems

*Reference:* BankProof — "Formally verifiable, real-time proof of bank
solvency" (arXiv preprint, to be posted; arXiv ID **TBD**).
Source repository: https://github.com/ScorpionCodeBr/bank-proof
(docs/02-formal-model.md Invariants 1, 8, 9; docs/04-proof-of-liabilities.md).
Definitions: `BankProofMerkleDefs.lean` (intended for
`FormalConjecturesForMathlib/BankProof/MerkleSumTree.lean`).

## Status — READ THIS FIRST

**DRAFT, not yet submitted, not yet type-checked.** This file was
drafted locally; no Lean toolchain is installed on the drafting
machine, so `lake build` has NOT been run on it. It must be checked
against a checkout of `google-deepmind/formal-conjectures` and fixed
before any issue or PR is opened.

## Why these statements are NOT labelled `research open`

The Merkle sum-tree theorems below are **provable by induction on
the tree** — they are the arithmetic backbone of the BankProof
liability proof, not open mathematical conjectures. Labelling them
`@[category research open]` would be a mislabel: that tag means "an
unsolved open mathematical problem or conjecture for which no
solution or proof is currently accepted". They are likewise NOT
`research solved`: no proof exists yet in Lean (the statements below
still carry `sorry`), and the `Arxiv` folder of this repository
accepts **only open problems** from arXiv, so a solved-problem file
does not belong there either.

The honest categories, per CONTRIBUTING.md, are:

- `@[category API]` — the statements construct basic theory around
  the newly introduced `MerkleSumTree` definition;
- `@[category test]` — the decidability statement is a unit-test-style
  check on the `Snapshot`/`isValidProof` definitions.

For the same reason this file does **not** go in
`FormalConjectures/Arxiv/` (open problems from arXiv only). It
belongs in `FormalConjectures/Other/`, the folder for sources that
do not fit the listed ones, with the arXiv preprint cited as the
reference. If the maintainers prefer a different home, that is a
question for the discussion issue (see `README.md` in this folder)
before the PR.

## What would be genuinely open

The genuinely open research question behind BankProof is not these
theorems. It is whether a *complete* proof system — one that also
closes the gap the tree alone cannot close (the bank might simply
omit an account from the leaf set; completeness then relies on
depositor self-checks, reconciliation and attestation, see
docs/04-proof-of-liabilities.md and docs/07-threat-model-and-limits.md)
— can be made sound, practical and incentive-compatible. That is a
systems/economics question, not a Lean theorem, and it is deliberately
NOT stated here as a fake `research open` conjecture.

## The challenge, in one sentence

Prove the statements below with **no `sorry`** (Formal Conjectures
allows `sorry` in the *statement* file, since the statements are the
contribution; a proof, when supplied, lives in the contributor's own
repository and is linked with `@[formal_proof]`). The same statements
are issued as a challenge in the BankProof repository itself — see
the outreach drafts in `submissions/outreach/`.
-/

@[expose] public section

namespace BankProofMerkle

open BankProof MerkleSumTree

/-- The root total of a Merkle sum tree is the sum of its leaf
balances (Invariant 8, docs/02-formal-model.md: "Σ liabilities in
the Merkle sum tree = L"). In particular, the published total `L`
is exactly the sum over the committed leaf set — no account is
silently dropped from the total, and none is added to it. -/
@[category API, AMS 05 68]
theorem total_eq_sum_leaf_balances (t : MerkleSumTree) :
    t.total = (t.leaves.map Leaf.balance).sum := by
  sorry

/-- No double counting (Invariant 9): if account identifiers are
distinct, each leaf contributes its balance exactly once to the
root total. Equivalently, the leaf list has no duplicates and its
length is the leaf count of the tree. -/
@[category API, AMS 05 68]
theorem no_double_count (t : MerkleSumTree)
    (h : (t.leaves.map Leaf.id).Nodup) :
    t.leaves.length = t.leafCount ∧
      t.total = (t.leaves.map Leaf.balance).sum := by
  sorry

/-- A leaf's balance never exceeds the root total: the tree cannot
hide a liability larger than the published total inside a subtree. -/
@[category API, AMS 05 68]
theorem leaf_balance_le_total (t : MerkleSumTree) (l : Leaf)
    (h : t.contains l) : l.balance ≤ t.total := by
  sorry

/-- Soundness of the inclusion verifier: if a path verifies a leaf
balance against the claimed root total, then that leaf really is
in the tree and its balance is part of the root total. A bank
cannot exhibit a "verifying" path for an account it did not commit
to the tree. (The hash check on the path is abstracted away; see
the header note in `BankProofMerkleDefs.lean`.) -/
@[category API, AMS 05 68]
theorem inclusion_verifier_sound (t : MerkleSumTree) (l : Leaf)
    (path : InclusionPath) (h : verifies l.balance path t.total) :
    t.contains l ∧ l.balance ≤ t.total := by
  sorry

/-- Completeness of the inclusion verifier: every leaf of the tree
has an inclusion path that verifies against the root total. Any
depositor can therefore be given a proof of her own balance in
`O(log n)` steps (docs/04-proof-of-liabilities.md). -/
@[category API, AMS 05 68]
theorem inclusion_verifier_complete (t : MerkleSumTree) (l : Leaf)
    (h : t.contains l) :
    ∃ path : InclusionPath, verifies l.balance path t.total := by
  sorry

/-- Negative balances are inexpressible: every leaf balance is a
natural number, so no fake negative leaf can cancel a real one.
Stated as a unit-test-style check on the definition itself. -/
@[category test, AMS 05 68]
theorem no_negative_leaf (t : MerkleSumTree) (l : Leaf)
    (h : t.contains l) : 0 ≤ l.balance := by
  sorry

/-- The snapshot validity check is decidable by computation: whether
a published snapshot satisfies Invariants 1, 2, 5, 6, 7 can be
settled mechanically from the numbers alone, with no human
judgement. This is the property that makes "solvency stops being a
claim and becomes a proof anyone can verify" (BankProof README)
a precise statement. -/
@[category test, AMS 68 91]
theorem snapshot_valid_isDecidable (s : Snapshot) :
    Decidable (isValidProof s) := by
  sorry

end BankProofMerkle
