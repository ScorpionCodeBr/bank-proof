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

/-!
# BankProof Merkle sum-tree definitions (DRAFT — not yet submitted)

Status: **DRAFT, prepared locally, not submitted.** This file has NOT
been type-checked against the `formal-conjectures` repository: no Lean
toolchain (`lean` / `lake` / `elan`) is installed on the machine where
it was drafted, so `lake build` has not been run on it. Treat every
declaration below as a draft to be checked and fixed before any PR.

Intended destination (per
`google-deepmind/formal-conjectures/CONTRIBUTING.md`): definitions
needed to formulate a conjecture live in a separate file under
`FormalConjecturesForMathlib/`, in the appropriate subdirectory, and
the file must be added to the index in `FormalConjecturesForMathlib.lean`.
Suggested destination for this file:
`FormalConjecturesForMathlib/BankProof/MerkleSumTree.lean`.

Source: BankProof — "Formally verifiable, real-time proof of bank
solvency" (arXiv preprint, to be posted; arXiv ID **TBD** — no ID has
been assigned and none is invented here). The definitions formalise
docs/04-proof-of-liabilities.md (Merkle sum trees) and
docs/02-formal-model.md (Invariants 1, 8, 9) of the BankProof
repository, https://github.com/ScorpionCodeBr/bank-proof

Deliberate abstraction: the cryptographic hash is **not** modelled.
A Merkle sum tree's binding property ("the root commits to the leaf
set") rests on collision-resistance of the hash function, which is a
cryptographic assumption, not a theorem of Lean. What Lean *can*
prove — and what the theorems in `BankProofMerkle.lean` state — is
the arithmetic of the tree: the root total is the sum of the leaves,
each leaf is counted exactly once, and an inclusion path that
verifies against the root total really does witness membership of
that leaf. The hash layer is abstracted away by identifying a leaf
by its (pseudonymous) account identifier.
-/

module

public import Mathlib.Data.List.Basic
public import Mathlib.Algebra.BigOperators.Group.List

@[expose] public section

namespace BankProof

/-- A liability account as a leaf of the sum tree: a pseudonymous
account identifier and a non-negative balance. Balances are natural
numbers (smallest currency unit), so a negative leaf — the classic
trick of cancelling a real balance with a fake negative one, see
docs/04-proof-of-liabilities.md — cannot even be expressed. -/
structure Leaf where
  id : ℕ
  balance : ℕ
deriving DecidableEq

/-- A Merkle sum tree over liability accounts. An internal node has
no balance of its own: its committed total is the sum of its
children's totals. -/
inductive MerkleSumTree where
  | leaf : Leaf → MerkleSumTree
  | node : MerkleSumTree → MerkleSumTree → MerkleSumTree
deriving DecidableEq

namespace MerkleSumTree

/-- The list of leaves of a tree, left to right. -/
def leaves : MerkleSumTree → List Leaf
  | .leaf l => [l]
  | .node a b => a.leaves ++ b.leaves

/-- The total committed by the root: the sum of all leaf balances. -/
def total : MerkleSumTree → ℕ
  | .leaf l => l.balance
  | .node a b => a.total + b.total

/-- The number of accounts committed by the tree. -/
def leafCount : MerkleSumTree → ℕ
  | .leaf _ => 1
  | .node a b => a.leafCount + b.leafCount

/-- An inclusion path: the list of sibling subtree totals on the
path from a leaf to the root. Each step records whether the current
subtree is the left child (`true`) or the right child (`false`) and
the total of its sibling subtree. The hash values on the path are
abstracted away (see the header note); the verifier below checks
the arithmetic part of the inclusion proof. -/
abbrev InclusionPath := List (Bool × ℕ)

/-- Fold an inclusion path starting from a leaf balance, accumulating
the total of the subtree that contains the leaf at each level. -/
def foldPath (bal : ℕ) : InclusionPath → ℕ
  | [] => bal
  | (_, sib) :: rest => foldPath (bal + sib) rest

/-- The arithmetic inclusion verifier: a path verifies a leaf
`(id, bal)` against a claimed root total `R` when folding the path
from `bal` reproduces `R`. (A production verifier would also check
the hashes on the path; that check is a cryptographic assumption,
not part of this statement.) -/
def verifies (bal : ℕ) (path : InclusionPath) (rootTotal : ℕ) : Prop :=
  foldPath bal path = rootTotal

/-- A leaf is present in a tree when it occurs in the leaf list. -/
def contains (t : MerkleSumTree) (l : Leaf) : Prop :=
  l ∈ t.leaves

end MerkleSumTree

/-- A published balance-sheet snapshot, ported from
`formal/BankProof.lean` in the BankProof repository. Amounts are
rational numbers in a single reporting currency at one timestamp.
Only the fields needed for the decidability statement are used here;
the full invariant list is docs/02-formal-model.md. -/
structure Snapshot where
  assets : Rat
  liabilities : Rat
  equity : Rat
  cet1 : Rat
  tier1 : Rat
  totalCapital : Rat
  rwa : Rat
  totalExposure : Rat
  hqla : Rat
  netOutflows30d : Rat
  asf : Rat
  rsf : Rat

/-- Invariant 1 (docs/02-formal-model.md): the balance-sheet identity. -/
def balanceSheetIdentity (s : Snapshot) : Prop :=
  s.assets = s.liabilities + s.equity

/-- Invariant 2: CET1 ratio ≥ 4.5% (before buffers). -/
def cet1RatioOk (s : Snapshot) : Prop :=
  s.rwa > 0 → s.cet1 / s.rwa ≥ 45 / 1000

/-- Invariant 5: leverage ratio ≥ 3%. -/
def leverageOk (s : Snapshot) : Prop :=
  s.totalExposure > 0 → s.tier1 / s.totalExposure ≥ 3 / 100

/-- Invariant 6: LCR ≥ 100%. -/
def lcrOk (s : Snapshot) : Prop :=
  s.netOutflows30d > 0 → s.hqla / s.netOutflows30d ≥ 1

/-- Invariant 7: NSFR ≥ 100%. -/
def nsfrOk (s : Snapshot) : Prop :=
  s.rsf > 0 → s.asf / s.rsf ≥ 1

/-- A snapshot is a valid proof object only if all invariants hold.
(This is the `isValidProof` of `formal/BankProof.lean`.) -/
def isValidProof (s : Snapshot) : Prop :=
  balanceSheetIdentity s ∧ cet1RatioOk s ∧ leverageOk s ∧
    lcrOk s ∧ nsfrOk s

end BankProof
