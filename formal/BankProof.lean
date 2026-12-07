/-- BankProof — Lean sketch (v0.1).
    This is a starting sketch, not a completed formalisation.
    It states the core invariants from docs/02-formal-model.md
    as Lean definitions and theorems to be proved. Contributions
    completing the proofs are welcome. -/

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

/-- Invariant 1: the balance-sheet identity. -/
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

/-- A snapshot is a valid proof object only if all invariants hold. -/
def isValidProof (s : Snapshot) : Prop :=
  balanceSheetIdentity s ∧ cet1RatioOk s ∧ leverageOk s ∧ lcrOk s ∧ nsfrOk s

-- TODO: prove that `isValidProof` is decidable by computation,
-- and connect it to the Merkle-sum-tree completeness invariant
-- (Invariant 8) once liabilities are modelled as a list.
--
-- The Merkle sum tree challenge is now stated as genuine theorems
-- in `formal/BankProofChallenge.lean` (inclusion soundness and
-- completeness, root sum = leaf sum, no double counting, no
-- omission, root binding, plus a proved decidability result for
-- the snapshot ratio checks). See `CHALLENGE.md`.
