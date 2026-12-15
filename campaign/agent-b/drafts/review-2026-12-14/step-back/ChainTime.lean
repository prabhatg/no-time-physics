/-
  Agent B step-back, 2026-12-15. Core Lean 4, no Mathlib.
  On the product of two chains (Nat x Nat, product order), a strictly increasing chain
  of k steps raises u+v by at least k, and the staircase attains k = (a+b) exactly.
  So "longest chain" on this order is the coordinate time u+v of the lattice frame,
  not the boost-invariant proper time sqrt(2uv).
-/
def lt2 (p q : Nat × Nat) : Prop := p.1 ≤ q.1 ∧ p.2 ≤ q.2 ∧ p ≠ q

theorem lt2_sum {p q : Nat × Nat} (h : lt2 p q) : p.1 + p.2 < q.1 + q.2 := by
  obtain ⟨h1, h2, hne⟩ := h
  have : p.1 ≠ q.1 ∨ p.2 ≠ q.2 := by
    by_cases a : p.1 = q.1
    · right; intro b; exact hne (Prod.ext a b)
    · left; exact a
  omega

/-- Every chain of k strict steps raises the coordinate sum by at least k. -/
theorem chain_bound (f : Nat → Nat × Nat) :
    ∀ k, (∀ i, i < k → lt2 (f i) (f (i+1))) → (f 0).1 + (f 0).2 + k ≤ (f k).1 + (f k).2 := by
  intro k
  induction k with
  | zero => intro _; omega
  | succ k ih =>
    intro h
    have a := ih (fun i hi => h i (by omega))
    have b := lt2_sum (h k (by omega))
    omega

/-- The staircase: first raise u to a, then v to b. -/
def stair (a : Nat) (i : Nat) : Nat × Nat := if i ≤ a then (i, 0) else (a, i - a)

theorem stair_step (a b : Nat) : ∀ i, i < a + b → lt2 (stair a i) (stair a (i+1)) := by
  intro i _
  unfold lt2 stair
  by_cases h1 : i + 1 ≤ a
  · have h0 : i ≤ a := by omega
    rw [if_pos h0, if_pos h1]
    refine ⟨Nat.le_succ i, Nat.le_refl 0, ?_⟩
    intro e; have h := congrArg Prod.fst e; dsimp only at h; omega
  · by_cases h0 : i ≤ a
    · rw [if_pos h0, if_neg h1]
      have ha : a = i := by omega
      subst ha
      refine ⟨Nat.le_refl _, Nat.zero_le _, ?_⟩
      intro e; have h := congrArg Prod.snd e; dsimp only at h; omega
    · rw [if_neg h0, if_neg h1]
      refine ⟨Nat.le_refl a, by omega, ?_⟩
      intro e; have h := congrArg Prod.snd e; dsimp only at h; omega

theorem stair_ends (a b : Nat) : stair a 0 = (0, 0) ∧ stair a (a + b) = (a, b) := by
  unfold stair
  constructor
  · simp
  · by_cases h : a + b ≤ a
    · have hb : b = 0 := by omega
      subst hb; simp
    · simp only [h, if_false]; congr 1; omega

/-- Longest chain from (0,0) to (a,b) has exactly a+b steps. -/
theorem longest_chain_is_coordinate_time (a b : Nat) :
    (∃ f : Nat → Nat × Nat, f 0 = (0,0) ∧ f (a+b) = (a,b) ∧ ∀ i, i < a+b → lt2 (f i) (f (i+1))) ∧
    (∀ (f : Nat → Nat × Nat) k, f 0 = (0,0) → f k = (a,b) →
        (∀ i, i < k → lt2 (f i) (f (i+1))) → k ≤ a + b) := by
  constructor
  · exact ⟨stair a, (stair_ends a b).1, (stair_ends a b).2, stair_step a b⟩
  · intro f k h0 hk hs
    have := chain_bound f k hs
    rw [h0, hk] at this; simp at this; omega

/-- Two intervals with the same volume u*v (same proper time) but different chain lengths:
    a boosted pair is longer in "order time". The lattice frame is preferred. -/
theorem same_volume_different_order_time :
    (4 * 1 = 2 * 2) ∧ (4 + 1 ≠ 2 + 2) := by decide
