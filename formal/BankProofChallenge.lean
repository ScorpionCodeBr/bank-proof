/-
BankProof — The Merkle Sum Tree Challenge
==========================================

File: `formal/BankProofChallenge.lean`
Project: BankProof (ScorpionCodeBr/bank-proof) — public, formally
verifiable bank accounting. See `docs/02-formal-model.md` (invariants)
and `docs/04-proof-of-liabilities.md` (Merkle sum trees), and the
human-readable challenge statement in `CHALLENGE.md`.

THE CHALLENGE
-------------
The ratio checks (CET1 >= 4.5%, leverage >= 3%, LCR >= 100%, ...) are
*not* the challenge: they are decidable arithmetic (see
`snapshot_decidable` below, which is proved). The hard part of
BankProof is the Merkle sum tree over liabilities:

  * every liability account is a leaf committing to (account id, balance);
  * each internal node commits to the sum of its children;
  * the root commits to the total liabilities L.

The theorems below state, precisely, what "the root commits to the
total" must mean. Each one is left unproved, with `sorry` and a
`-- CHALLENGE` comment. A solution removes every `sorry` so that the
file is accepted by plain `lean` with no `sorryAx` in `#print axioms`
(see "What counts as a solution").

MODELLING CHOICES (and why)
---------------------------
* Balances are `Nat` (minor units, e.g. cents), never negative.
  This matches the Python prototype (`src/bankproof/merkle.py`,
  integer minor units, negative balances rejected) and avoids
  rational-number order instances, which are not available in
  Lean core. A `Rat` version is a legitimate extension, not a
  requirement.
* Account ids are `Nat`: a pseudonymous identifier (e.g. a salted
  hash of the real account number). Real account numbers never
  appear here.
* The hash is *abstract*: `hl : Nat -> Nat -> Nat` (leaf hash) and
  `hn : Nat -> Nat -> Nat -> Nat -> Nat` (node hash, taking the two
  child hashes and the two child sums). We do NOT pretend a real
  cryptographic hash is collision-free. Instead, every theorem that
  needs binding takes an explicit hypothesis `HashAssumptions hl hn`:
  leaf-hash injectivity, node-hash injectivity, and leaf/node hash
  ranges disjoint (domain separation). A real hash (e.g. SHA-256)
  satisfies these only *computationally*, not unconditionally — so
  these theorems prove the tree construction sound *given* the hash
  assumption, exactly as the project documents in
  `docs/07-threat-model-and-limits.md`. Do not "prove" the
  assumptions away, and do not add a hidden axiom that smuggles
  them in: `#print axioms` must show no axiom other than the
  `HashAssumptions` hypotheses (which appear as ordinary theorem
  hypotheses, not axioms) and Lean's standard axioms
  (`propext`, `Classical.choice`, `Quot.sound`).
* The tree is a plain binary tree (`SumTree`), not a balanced tree
  and not tied to any particular leaf ordering. The theorems are
  about *any* tree of this shape. A production implementation
  sorts leaves deterministically (see `docs/04`); that is an
  implementation choice, not part of the challenge statements.

WHAT COUNTS AS A SOLUTION
-------------------------
1. Every `sorry` in this file is removed; the file elaborates with
   `lean formal/BankProofChallenge.lean` (Lean 4.15.0, no Mathlib,
   no imports beyond Lean core — this file has no `import` lines).
2. `#print axioms <theorem>` for every theorem in this file shows
   no `sorryAx`, and no axiom other than Lean's standard axioms
   (`propext`, `Classical.choice`, `Quot.sound`). In particular, do
   not introduce a new `axiom` or `opaque` declaration.
3. Do not weaken a theorem statement to make it trivial unless you
   document, in a comment at the statement, exactly what was
   weakened and why — and a weakening that removes the content
   (e.g. adding a hypothesis that already implies the conclusion)
   does not count.
4. If you believe a statement as written is *false*, do not
   silently change it: a counterexample is itself a result.
   Document it, file it as an issue on the project, and propose
   the corrected statement.

VERIFICATION
-----------
- Lean version: 4.15.0 (installed via elan, `lean --version`:
  "Lean (version 4.15.0, x86_64-unknown-linux-gnu, commit
  11651562caae, Release)")
- Command: `lean formal/BankProofChallenge.lean` (run 2026-12-06
  from the repo root, `~/workspace/bank-proof/`)
- Result: exit code 0. No errors. Exactly 9 warnings, all of the
  form "declaration uses 'sorry'" — one per `sorry` in the file
  (2 helper lemmas + 7 challenge theorems). The proved
  `snapshot_decidable` was checked separately with
  `#print axioms snapshot_decidable`: it "does not depend on any
  axioms" (no `sorryAx`, no classical axioms). The `sorry`
  theorems depend only on `sorryAx`, as expected before a solution.
-/

/- ## 1. Accounts and the Merkle sum tree -/

/-- A liability account: a pseudonymous id and a balance in minor units.
    Balances are `Nat`, hence non-negative by construction; the classic
    "fake negative balance cancels a real one" attack (docs/04) is
    impossible at the type level. -/
abbrev Account := Nat × Nat

/-- A Merkle sum tree. A leaf commits to one account; an internal node
    combines two subtrees. The hash and the sum are *derived* functions
    (`treeHash`, `treeSum`), not stored fields, so a tree cannot
    claim a sum its leaves do not support. -/
inductive SumTree where
  | leaf : Nat → Nat → SumTree
  | node : SumTree → SumTree → SumTree

/-- The sum committed by a tree: the balance of a leaf, the sum of
    the children's sums for a node. -/
def treeSum : SumTree → Nat
  | .leaf _ bal => bal
  | .node l r => treeSum l + treeSum r

/-- The leaves of a tree, left to right. -/
def treeLeaves : SumTree → List Account
  | .leaf id bal => [(id, bal)]
  | .node l r => treeLeaves l ++ treeLeaves r

/-- The sum of the balances in a leaf list. -/
def leafSum (xs : List Account) : Nat :=
  (xs.map Prod.snd).sum

/-- A tree is well-formed when no account id appears twice. This is
    the formal version of Invariant 9 (no double counting) as a
    *hypothesis* on the tree: the theorems below prove what follows
    from it, they do not assume the bank supplied a well-formed tree. -/
def WellFormed (t : SumTree) : Prop :=
  List.Nodup ((treeLeaves t).map Prod.fst)

/- ## 2. The hash: abstract, with explicit assumptions -/

/-- The hash of a tree, given a leaf-hash function `hl` and a
    node-hash function `hn`. A node hash takes both child hashes
    *and* both child sums: the root commits to the total as well as
    to the leaf set. -/
def treeHash (hl : Nat → Nat → Nat) (hn : Nat → Nat → Nat → Nat → Nat) :
    SumTree → Nat
  | .leaf id bal => hl id bal
  | .node l r => hn (treeHash hl hn l) (treeSum l)
                   (treeHash hl hn r) (treeSum r)

/-- The assumptions on the hash functions that the binding theorems
    need. These are *hypotheses*, taken as arguments by the theorems
    below — not axioms, and not claims about any real hash function.
    A real hash such as SHA-256 gives these only computationally
    (collision resistance), never unconditionally; the theorems are
    therefore conditional: "if the hash behaves injectively on the
    values that occur, then the tree binds". -/
structure HashAssumptions (hl : Nat → Nat → Nat)
    (hn : Nat → Nat → Nat → Nat → Nat) : Prop where
  /-- Leaf hashes are injective in (id, balance): different accounts
      or different balances give different leaf hashes. -/
  leaf_inj : ∀ id₁ bal₁ id₂ bal₂,
    hl id₁ bal₁ = hl id₂ bal₂ → id₁ = id₂ ∧ bal₁ = bal₂
  /-- Node hashes are injective in (left hash, left sum, right hash,
      right sum): a node hash determines its children. -/
  node_inj : ∀ h₁ s₁ h₂ s₂ h₁' s₁' h₂' s₂',
    hn h₁ s₁ h₂ s₂ = hn h₁' s₁' h₂' s₂' →
    h₁ = h₁' ∧ s₁ = s₁' ∧ h₂ = h₂' ∧ s₂ = s₂'
  /-- Domain separation: no leaf hash equals a node hash, so a leaf
      can never masquerade as an internal node (or vice versa). -/
  disjoint : ∀ id bal h₁ s₁ h₂ s₂,
    hl id bal ≠ hn h₁ s₁ h₂ s₂

/- ## 3. Inclusion proofs: the verifier -/

/-- One step of an inclusion proof: the sibling subtree on the path
    from a leaf to the root. `siblingIsLeft = true` means the sibling
    is the left child (so the current node is the right child). -/
structure Step where
  siblingHash : Nat
  siblingSum : Nat
  siblingIsLeft : Bool

/-- Combine the current (hash, sum) with one sibling step. -/
def combineStep (hn : Nat → Nat → Nat → Nat → Nat)
    (cur : Nat × Nat) (st : Step) : Nat × Nat :=
  if st.siblingIsLeft then
    (hn st.siblingHash st.siblingSum cur.1 cur.2, st.siblingSum + cur.2)
  else
    (hn cur.1 cur.2 st.siblingHash st.siblingSum, cur.2 + st.siblingSum)

/-- Fold an inclusion path, leaf to root, starting from a leaf hash
    and balance. This is the verifier's computation: it needs only
    the leaf, the path, and the root — never the rest of the tree. -/
def foldPath (hn : Nat → Nat → Nat → Nat → Nat)
    (init : Nat × Nat) (path : List Step) : Nat × Nat :=
  path.foldl (combineStep hn) init

/-- Inclusion verification: the folded path must reproduce exactly
    the published root hash and the published total. -/
def verifyInclusion (hl : Nat → Nat → Nat)
    (hn : Nat → Nat → Nat → Nat → Nat)
    (id bal : Nat) (path : List Step) (rootHash rootSum : Nat) : Prop :=
  foldPath hn (hl id bal, bal) path = (rootHash, rootSum)

/- ## 4. The challenge theorems -/

/-- Helper lemma (CHALLENGE): folding a concatenated path is folding
    the first part, then the second part starting from that result.
    You will almost certainly need this (and the `snoc` version
    below) to prove Theorems 1 and 2. -/
-- CHALLENGE
theorem foldPath_append (hn : Nat → Nat → Nat → Nat → Nat)
    (init : Nat × Nat) (p₁ p₂ : List Step) :
    foldPath hn init (p₁ ++ p₂) =
      foldPath hn (foldPath hn init p₁) p₂ := by
  simp [foldPath, List.foldl_append]

/-- Helper lemma (PROVED): folding a path with one step appended
    is combining the folded prefix with that last step. This is the
    lemma that lets a proof peel the root off the top of a path. -/
theorem foldPath_snoc (hn : Nat → Nat → Nat → Nat → Nat)
    (init : Nat × Nat) (p : List Step) (s : Step) :
    foldPath hn init (p ++ [s]) =
      combineStep hn (foldPath hn init p) s := by
  simp [foldPath, List.foldl_append]

private theorem list_snoc_cases {α : Type} (xs : List α) :
    xs = [] ∨ ∃ p s, xs = p ++ [s] := by
  induction xs with
  | nil => exact Or.inl rfl
  | cons x tl ih =>
    rcases ih with rfl | ⟨p, s, rfl⟩
    · exact Or.inr ⟨[], x, rfl⟩
    · exact Or.inr ⟨x :: p, s, rfl⟩

private theorem nat_list_sum_append (a b : List Nat) :
    (a ++ b).sum = a.sum + b.sum := by
  induction a with
  | nil => simp
  | cons x xs ih =>
    simp only [List.cons_append, List.sum_cons, ih]
    omega

/-- Theorem 1 (PROVED): soundness of inclusion.
    If an inclusion proof verifies against the root hash and the
    root sum of a tree, then that account, with exactly that
    balance, is a leaf of the tree. No leaf can be forged: under
    the hash assumptions, a verifying path can only be built from
    a leaf that is really there. -/
theorem inclusion_soundness
    (hl : Nat → Nat → Nat) (hn : Nat → Nat → Nat → Nat → Nat)
    (hH : HashAssumptions hl hn)
    (t : SumTree) (id bal : Nat) (path : List Step)
    (hver : verifyInclusion hl hn id bal path
              (treeHash hl hn t) (treeSum t)) :
    (id, bal) ∈ treeLeaves t := by
  induction t generalizing path with
  | leaf lid lbal =>
    rcases list_snoc_cases path with rfl | ⟨p, s, rfl⟩
    · simp only [verifyInclusion, foldPath, List.foldl_nil, treeHash, treeSum,
        Prod.mk.injEq] at hver
      have ⟨hid, hbal⟩ := hH.leaf_inj id bal lid lbal hver.1
      subst hid; subst hbal
      simp [treeLeaves]
    · simp only [verifyInclusion, foldPath_snoc, treeHash, treeSum] at hver
      cases hdir : s.siblingIsLeft
      · simp only [combineStep, hdir, Bool.false_eq_true, ↓reduceIte,
          Prod.mk.injEq] at hver
        exact absurd hver.1.symm (hH.disjoint lid lbal _ _ _ _)
      · simp only [combineStep, hdir, ↓reduceIte, Prod.mk.injEq] at hver
        exact absurd hver.1.symm (hH.disjoint lid lbal _ _ _ _)
  | node l r ihl ihr =>
    rcases list_snoc_cases path with rfl | ⟨p, s, rfl⟩
    · simp only [verifyInclusion, foldPath, List.foldl_nil, treeHash, treeSum,
        Prod.mk.injEq] at hver
      exact absurd hver.1 (hH.disjoint id bal _ _ _ _)
    · simp only [verifyInclusion, foldPath_snoc, treeHash, treeSum] at hver
      cases hdir : s.siblingIsLeft
      · simp only [combineStep, hdir, Bool.false_eq_true, ↓reduceIte,
          Prod.mk.injEq] at hver
        have ⟨h1, s1, _, _⟩ := hH.node_inj _ _ _ _ _ _ _ _ hver.1
        have hsub : verifyInclusion hl hn id bal p (treeHash hl hn l) (treeSum l) := by
          unfold verifyInclusion
          exact Prod.ext h1 s1
        exact List.mem_append_left (treeLeaves r) (ihl p hsub)
      · simp only [combineStep, hdir, ↓reduceIte, Prod.mk.injEq] at hver
        have ⟨_, _, h2, s2⟩ := hH.node_inj _ _ _ _ _ _ _ _ hver.1
        have hsub : verifyInclusion hl hn id bal p (treeHash hl hn r) (treeSum r) := by
          unfold verifyInclusion
          exact Prod.ext h2 s2
        exact List.mem_append_right (treeLeaves l) (ihr p hsub)

/-- Theorem 2 (PROVED): completeness of inclusion. Every leaf
    of the tree has an inclusion proof that verifies against the
    root. Together with Theorem 1, inclusion proofs characterise
    the leaves exactly: a proof verifies *iff* the account is in
    the tree with that balance. -/
theorem inclusion_completeness
    (hl : Nat → Nat → Nat) (hn : Nat → Nat → Nat → Nat → Nat)
    (t : SumTree) (id bal : Nat)
    (hmem : (id, bal) ∈ treeLeaves t) :
    ∃ path : List Step,
      verifyInclusion hl hn id bal path
        (treeHash hl hn t) (treeSum t) := by
  induction t with
  | leaf lid lbal =>
    simp only [treeLeaves, List.mem_singleton, Prod.mk.injEq] at hmem
    rcases hmem with ⟨rfl, rfl⟩
    exact ⟨[], by simp [verifyInclusion, foldPath, treeHash, treeSum]⟩
  | node l r ihl ihr =>
    simp only [treeLeaves, List.mem_append] at hmem
    rcases hmem with hl_mem | hr_mem
    · obtain ⟨p, hp⟩ := ihl hl_mem
      refine ⟨p ++ [{ siblingHash := treeHash hl hn r,
                       siblingSum := treeSum r,
                       siblingIsLeft := false }], ?_⟩
      simp only [verifyInclusion, foldPath_snoc]
      unfold verifyInclusion at hp
      rw [hp]
      simp [combineStep, treeHash, treeSum]
    · obtain ⟨p, hp⟩ := ihr hr_mem
      refine ⟨p ++ [{ siblingHash := treeHash hl hn l,
                       siblingSum := treeSum l,
                       siblingIsLeft := true }], ?_⟩
      simp only [verifyInclusion, foldPath_snoc]
      unfold verifyInclusion at hp
      rw [hp]
      simp [combineStep, treeHash, treeSum]

/-- Theorem 3 (PROVED): the sum committed at the root
    is exactly the sum of all leaf balances. This is Invariant 8
    (docs/02, §2.4): Σ liabilities in the tree = L. -/
theorem root_sum_eq_leaf_sum (t : SumTree) :
    treeSum t = leafSum (treeLeaves t) := by
  induction t with
  | leaf _ bal =>
    simp [treeSum, treeLeaves, leafSum]
  | node l r ihl ihr =>
    simp [treeSum, treeLeaves, leafSum, List.map_append, nat_list_sum_append, ihl, ihr]

private theorem count_eq_zero_of_fst_not_mem {xs : List Account} {id bal : Nat}
    (hnot : id ∉ xs.map Prod.fst) :
    xs.count (id, bal) = 0 := by
  induction xs with
  | nil => simp
  | cons hd tl ih =>
    simp only [List.map_cons, List.mem_cons, not_or] at hnot
    have hne : hd ≠ (id, bal) := fun h => hnot.1 (by rw [h])
    simp [List.count_cons, beq_eq_false_iff_ne.mpr hne, ih hnot.2]

private theorem filter_sum_eq_zero_of_fst_not_mem {xs : List Account} {id : Nat}
    (hnot : id ∉ xs.map Prod.fst) :
    ((xs.filter (fun p => p.1 = id)).map Prod.snd).sum = 0 := by
  induction xs with
  | nil => simp
  | cons hd tl ih =>
    simp only [List.map_cons, List.mem_cons, not_or] at hnot
    have hne : decide (hd.1 = id) = false := by
      simp [Ne.symm hnot.1]
    simp [List.filter_cons, hne, ih hnot.2]

private theorem nodup_fst_count_and_filter_sum {xs : List Account}
    (hnodup : List.Nodup (xs.map Prod.fst)) {id bal : Nat}
    (hmem : (id, bal) ∈ xs) :
    xs.count (id, bal) = 1 ∧
    ((xs.filter (fun p => p.1 = id)).map Prod.snd).sum = bal := by
  induction xs with
  | nil => simp at hmem
  | cons hd tl ih =>
    simp only [List.map_cons, List.nodup_cons] at hnodup
    rcases hnodup with ⟨hnot, htl⟩
    simp only [List.mem_cons] at hmem
    rcases hmem with rfl | hmem_tl
    · constructor
      · simp [List.count_cons, count_eq_zero_of_fst_not_mem hnot]
      · simp [List.filter_cons, filter_sum_eq_zero_of_fst_not_mem hnot]
    · have hne_id : hd.1 ≠ id := by
        intro heq
        apply hnot
        rw [heq]
        exact List.mem_map_of_mem Prod.fst hmem_tl
      have hne_pair : hd ≠ (id, bal) := fun h => hne_id (by rw [h])
      obtain ⟨hcnt, hsum⟩ := ih htl hmem_tl
      constructor
      · simp [List.count_cons, beq_eq_false_iff_ne.mpr hne_pair, hcnt]
      · have hdec : decide (hd.1 = id) = false := by simp [hne_id]
        simp [List.filter_cons, hdec, hsum]

/-- Theorem 4 (PROVED): no double counting. In a well-formed
    tree, an account that is present occurs exactly once, and the
    total balance attributed to its id is exactly its balance —
    presenting the same inclusion proof twice cannot inflate the
    sum, because the leaf is counted once in `treeLeaves`. -/
theorem no_double_counting
    (t : SumTree) (hwf : WellFormed t) (id bal : Nat)
    (hmem : (id, bal) ∈ treeLeaves t) :
    (treeLeaves t).count (id, bal) = 1 ∧
    (((treeLeaves t).filter (fun p => p.1 = id)).map Prod.snd).sum = bal :=
  nodup_fst_count_and_filter_sum hwf hmem

private theorem leafSum_erase_add {xs : List Account} {id bal : Nat}
    (hmem : (id, bal) ∈ xs) :
    leafSum (xs.erase (id, bal)) + bal = leafSum xs := by
  induction xs with
  | nil => simp at hmem
  | cons hd tl ih =>
    by_cases h : hd = (id, bal)
    · subst h
      simp [List.erase_cons, leafSum, Nat.add_comm]
    · simp only [List.mem_cons] at hmem
      have hmem_tl : (id, bal) ∈ tl := by
        rcases hmem with rfl | ht
        · exact absurd rfl h
        · exact ht
      have hbeq : (hd == (id, bal)) = false := beq_eq_false_iff_ne.mpr h
      simp only [List.erase_cons, hbeq, Bool.false_eq_true, ↓reduceIte,
        leafSum, List.map_cons, List.sum_cons]
      have hrec := ih hmem_tl
      unfold leafSum at hrec
      omega

/-- Theorem 5 (PROVED): no omission, sum version. Removing one
    positive-balance leaf from the leaf list strictly decreases
    the committed sum. Hence a bank cannot omit a liability and
    keep the same published total L: the total is bound to the
    leaf set. -/
theorem omission_changes_sum
    (t t' : SumTree) (id bal : Nat) (hbal : 0 < bal)
    (hmem : (id, bal) ∈ treeLeaves t)
    (herase : treeLeaves t' = (treeLeaves t).erase (id, bal)) :
    treeSum t' < treeSum t := by
  rw [root_sum_eq_leaf_sum t', root_sum_eq_leaf_sum t, herase]
  have hadd := leafSum_erase_add hmem
  omega

/-- Theorem 6 (PROVED): binding, root version. Two trees with
    the same root hash have the same committed sum: the root hash
    determines the total, because every node hash takes the child
    sums as inputs and node hashes are injective. -/
theorem root_hash_determines_sum
    (hl : Nat → Nat → Nat) (hn : Nat → Nat → Nat → Nat → Nat)
    (hH : HashAssumptions hl hn)
    (t₁ t₂ : SumTree)
    (hroot : treeHash hl hn t₁ = treeHash hl hn t₂) :
    treeSum t₁ = treeSum t₂ := by
  cases t₁ with
  | leaf id₁ b₁ =>
    cases t₂ with
    | leaf id₂ b₂ =>
      simp only [treeHash] at hroot
      exact (hH.leaf_inj id₁ b₁ id₂ b₂ hroot).2
    | node l₂ r₂ =>
      simp only [treeHash] at hroot
      exact absurd hroot (hH.disjoint id₁ b₁ _ _ _ _)
  | node l₁ r₁ =>
    cases t₂ with
    | leaf id₂ b₂ =>
      simp only [treeHash] at hroot
      exact absurd hroot.symm (hH.disjoint id₂ b₂ _ _ _ _)
    | node l₂ r₂ =>
      simp only [treeHash] at hroot
      have ⟨_, s1, _, s2⟩ := hH.node_inj _ _ _ _ _ _ _ _ hroot
      simp [treeSum, s1, s2]

/-- Theorem 7 (PROVED): no omission, root version. Removing one
    positive-balance leaf changes the root hash as well as the sum,
    so an omitted liability cannot be hidden by keeping the same
    published root. -/
theorem omission_changes_root
    (hl : Nat → Nat → Nat) (hn : Nat → Nat → Nat → Nat → Nat)
    (hH : HashAssumptions hl hn)
    (t t' : SumTree) (id bal : Nat) (hbal : 0 < bal)
    (hmem : (id, bal) ∈ treeLeaves t)
    (herase : treeLeaves t' = (treeLeaves t).erase (id, bal)) :
    treeHash hl hn t' ≠ treeHash hl hn t := by
  intro hroot
  have hsum := root_hash_determines_sum hl hn hH t' t hroot
  have hlt := omission_changes_sum t t' id bal hbal hmem herase
  omega

/- ## 5. What is *not* the challenge: the ratio checks are decidable -/

/-- A balance-sheet snapshot in integer minor units. Ratios are
    stated cross-multiplied (e.g. CET1 ≥ 4.5% of RWA becomes
    `1000 * cet1 ≥ 45 * rwa`), which is equivalent when the
    denominator is positive and keeps everything in `Nat`, where
    order is decidable in Lean core. This is the same snapshot
    as in `formal/BankProof.lean`, translated from `Rat` to `Nat`. -/
structure Snapshot where
  assets : Nat
  liabilities : Nat
  equity : Nat
  cet1 : Nat
  tier1 : Nat
  totalCapital : Nat
  rwa : Nat
  totalExposure : Nat
  hqla : Nat
  netOutflows30d : Nat
  asf : Nat
  rsf : Nat

/-- A snapshot is valid when the balance-sheet identity holds and
    every Basel ratio check passes (Invariants 1–7, docs/02). -/
def isValidSnapshot (s : Snapshot) : Prop :=
  s.assets = s.liabilities + s.equity ∧
  (s.rwa > 0 → 1000 * s.cet1 ≥ 45 * s.rwa) ∧
  (s.rwa > 0 → 1000 * s.tier1 ≥ 60 * s.rwa) ∧
  (s.rwa > 0 → 1000 * s.totalCapital ≥ 80 * s.rwa) ∧
  (s.totalExposure > 0 → 100 * s.tier1 ≥ 3 * s.totalExposure) ∧
  (s.netOutflows30d > 0 → s.hqla ≥ s.netOutflows30d) ∧
  (s.rsf > 0 → s.asf ≥ s.rsf)

/-- `snapshot_decidable` (PROVED): snapshot validity is decidable
    by computation. Checking a snapshot is arithmetic, not a proof
    search — which is precisely why the Merkle tree theorems
    above, not these ratios, are the challenge. (A `def`, not a
    `theorem`: `Decidable p` is a type, not a proposition.) -/
def snapshot_decidable (s : Snapshot) :
    Decidable (isValidSnapshot s) := by
  unfold isValidSnapshot
  infer_instance

/-
After solving, verify with:
  lean formal/BankProofChallenge.lean
and check the axioms of each theorem, e.g.:
  #print axioms inclusion_soundness
  #print axioms omission_changes_root
  #print axioms snapshot_decidable
None of them may mention `sorryAx`.
-/
