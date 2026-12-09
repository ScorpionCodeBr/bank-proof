/- Scratch witness v2 (NOT part of the challenge file yet):
   HashAssumptions is satisfiable, machine-checked, no imports,
   Lean core only, NO omega — target: zero axioms.
   Built in research round 46 (2026-12-08).
   Strategy: triangular numbers by recursion (no division),
   Cantor-style pairing, tag 0/1 inside the pair for domain
   separation (no parity reasoning needed). -/

/-- Triangular numbers, by recursion: tri (n+1) = tri n + (n+1).
    No division is used anywhere in this file. -/
def tri : Nat → Nat
  | 0 => 0
  | n + 1 => tri n + (n + 1)

theorem tri_succ (n : Nat) : tri (n + 1) = tri n + (n + 1) := rfl

theorem tri_lt_succ (n : Nat) : tri n < tri (n + 1) := by
  rw [tri_succ]
  exact Nat.lt_add_of_pos_right (Nat.succ_pos n)

theorem tri_mono {m n : Nat} (h : m ≤ n) : tri m ≤ tri n := by
  induction h with
  | refl => exact Nat.le_refl _
  | step h ih => exact Nat.le_trans ih (Nat.le_of_lt (tri_lt_succ _))

/-- Cantor-style pairing: pair a b = tri (a+b) + b. -/
def pair (a b : Nat) : Nat := tri (a + b) + b

theorem pair_bounds (a b : Nat) :
    tri (a + b) ≤ pair a b ∧ pair a b < tri (a + b + 1) := by
  have h1 : tri (a + b + 1) = tri (a + b) + (a + b + 1) := tri_succ _
  constructor
  · exact Nat.le_add_right _ _
  · rw [h1]
    exact Nat.add_lt_add_left
      (Nat.lt_succ_of_le (Nat.le_add_left b a)) _

/-- `Nat.add_left_cancel` in Lean core depends on `propext`;
    this induction proof does not. -/
theorem add_left_cancel' {n m k : Nat} (h : n + m = n + k) :
    m = k := by
  induction n with
  | zero =>
    rw [Nat.zero_add, Nat.zero_add] at h
    exact h
  | succ n ih =>
    rw [Nat.succ_add, Nat.succ_add] at h
    exact ih (Nat.succ.inj h)

/-- `Nat.add_right_cancel` in Lean core depends on `propext`;
    this induction proof does not. -/
theorem add_right_cancel' {n m k : Nat} (h : n + k = m + k) :
    n = m := by
  induction k with
  | zero => exact h
  | succ k ih => exact ih (Nat.succ.inj h)

theorem pair_inj {a b c d : Nat} (h : pair a b = pair c d) :
    a = c ∧ b = d := by
  have hst : a + b = c + d := by
    obtain ⟨hb1, hb2⟩ := pair_bounds a b
    obtain ⟨hd1, hd2⟩ := pair_bounds c d
    have htri : a + b < c + d ∨ a + b = c + d ∨ c + d < a + b :=
      Nat.lt_trichotomy (a + b) (c + d)
    cases htri with
    | inl hlt =>
      have hle : tri (a + b + 1) ≤ tri (c + d) :=
        tri_mono (Nat.succ_le_of_lt hlt)
      have hb2' : pair c d < tri (a + b + 1) := by
        rw [← h]
        exact hb2
      have hlt2 : tri (a + b + 1) < tri (a + b + 1) :=
        Nat.lt_of_le_of_lt (Nat.le_trans hle hd1) hb2'
      exact (Nat.lt_irrefl _ hlt2).elim
    | inr hrest =>
      cases hrest with
      | inl heq => exact heq
      | inr hgt =>
        have hle : tri (c + d + 1) ≤ tri (a + b) :=
          tri_mono (Nat.succ_le_of_lt hgt)
        have hd2' : pair a b < tri (c + d + 1) := by
          rw [h]
          exact hd2
        have hlt2 : tri (c + d + 1) < tri (c + d + 1) :=
          Nat.lt_of_le_of_lt (Nat.le_trans hle hb1) hd2'
        exact (Nat.lt_irrefl _ hlt2).elim
  change tri (a + b) + b = tri (c + d) + d at h
  rw [hst] at h
  have hbd : b = d := add_left_cancel' h
  have hac : a = c := by
    rw [hbd] at hst
    exact add_right_cancel' hst
  exact ⟨hac, hbd⟩

/-- Witness leaf hash: tag 0. -/
def witHl (id bal : Nat) : Nat := pair 0 (pair id bal)

/-- Witness node hash: tag 1. -/
def witHn (h₁ s₁ h₂ s₂ : Nat) : Nat :=
  pair 1 (pair (pair h₁ s₁) (pair h₂ s₂))

/-- Copy of the challenge file's structure (verbatim fields),
    so this scratch file stays import-free. -/
structure HashAssumptions (hl : Nat → Nat → Nat)
    (hn : Nat → Nat → Nat → Nat → Nat) : Prop where
  leaf_inj : ∀ id₁ bal₁ id₂ bal₂,
    hl id₁ bal₁ = hl id₂ bal₂ → id₁ = id₂ ∧ bal₁ = bal₂
  node_inj : ∀ h₁ s₁ h₂ s₂ h₁' s₁' h₂' s₂',
    hn h₁ s₁ h₂ s₂ = hn h₁' s₁' h₂' s₂' →
    h₁ = h₁' ∧ s₁ = s₁' ∧ h₂ = h₂' ∧ s₂ = s₂'
  disjoint : ∀ id bal h₁ s₁ h₂ s₂,
    hl id bal ≠ hn h₁ s₁ h₂ s₂

/-- The witness: HashAssumptions is satisfiable. -/
theorem hashAssumptions_satisfiable :
    ∃ hl : Nat → Nat → Nat, ∃ hn : Nat → Nat → Nat → Nat → Nat,
      HashAssumptions hl hn := by
  refine ⟨witHl, witHn, ⟨?_, ?_, ?_⟩⟩
  · intro id₁ bal₁ id₂ bal₂ h
    have hp : pair id₁ bal₁ = pair id₂ bal₂ :=
      (pair_inj h).2
    exact pair_inj hp
  · intro h₁ s₁ h₂ s₂ h₁' s₁' h₂' s₂' h
    have hp : pair (pair h₁ s₁) (pair h₂ s₂) =
        pair (pair h₁' s₁') (pair h₂' s₂') :=
      (pair_inj h).2
    obtain ⟨h1, h2⟩ := pair_inj hp
    obtain ⟨a1, a2⟩ := pair_inj h1
    obtain ⟨b1, b2⟩ := pair_inj h2
    exact ⟨a1, a2, b1, b2⟩
  · intro id bal h₁ s₁ h₂ s₂ h
    exact Nat.noConfusion (pair_inj h).1

-- Sanity: the witness theorem depends on no axioms at all.
#print axioms hashAssumptions_satisfiable
#print axioms pair_inj
#print axioms tri_mono
#print axioms add_left_cancel'
#print axioms add_right_cancel'
