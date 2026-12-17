import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
noncomputable section
namespace Onset
open Finset
variable {V : Type} [Fintype V]
structure Net (V : Type) where
  d : V → ℕ
  W : V → V → ℝ
  seed : V → ℝ
  start : ∀ i, d i = 0 → 0 < seed i
  rest : ∀ i, d i ≠ 0 → seed i = 0
  localStep : ∀ i j, d j + 1 < d i → W i j = 0
  sign : ∀ i j, d j + 1 = d i → 0 ≤ W i j
  prev : ∀ i, 0 < d i → ∃ j, d j + 1 = d i ∧ 0 < W i j

def jet (g : Net V) : ℕ → V → ℝ
 | 0, i => g.seed i
 | n+1, i => ∑ j, g.W i j * jet g n j

theorem before (g : Net V) (n : ℕ) (i : V) (h : n < g.d i) :
    jet g n i = 0 := by
  induction n generalizing i with
  | zero => exact g.rest i (Nat.ne_of_gt h)
  | succ n ih =>
    rw [jet]
    apply sum_eq_zero
    intro j _
    by_cases hj : n < g.d j
    · rw [ih j hj, mul_zero]
    · rw [g.localStep i j (by omega), zero_mul]

theorem first (g : Net V) (n : ℕ) (i : V) (h : n = g.d i) :
    0 < jet g n i := by
  induction n generalizing i with
  | zero => exact g.start i h.symm
  | succ n ih =>
    rw [jet]
    apply sum_pos'
    · intro j _
      rcases lt_trichotomy (g.d j) n with a|a|a
      · rw [g.localStep i j (by omega), zero_mul]
      · exact mul_nonneg (g.sign i j (by omega)) (ih j a.symm).le
      · rw [before g n j a, mul_zero]
    · obtain ⟨j, hj, hp⟩ := g.prev i (by omega)
      exact ⟨j,mem_univ j,mul_pos hp (ih j (by omega))⟩

def coeff (g : Net V) (m : ℕ) (i : V) : ℝ :=
  if m % 2 = 1 then jet g (m/2) i / (Nat.factorial m : ℝ) else 0

theorem onset (g : Net V) (i : V) :
    (∀ m < 2*g.d i+1, coeff g m i = 0) ∧ 0 < coeff g (2*g.d i+1) i := by
  constructor
  · intro m hm
    unfold coeff
    split
    · rw [before g (m/2) i (by omega), zero_div]
    · rfl
  · unfold coeff
    rw [if_pos (by omega)]
    exact div_pos (first g _ i (by omega)) (by exact_mod_cast Nat.factorial_pos _)

theorem invariant (g h : Net V) (hd : g.d = h.d) (hs : g.seed = h.seed)
    (hw : ∀ i j, g.d j + 1 = g.d i → g.W i j = h.W i j)
    (n : ℕ) (i : V) (hi : n = g.d i) : jet g n i = jet h n i := by
  induction n generalizing i with
  | zero => simp [jet, hs]
  | succ n ih =>
    rw [jet, jet]
    apply sum_congr rfl
    intro j _
    rcases lt_trichotomy (g.d j) n with a|a|a
    · rw [g.localStep i j (by omega),h.localStep i j (by rw [←hd]; omega),zero_mul,zero_mul]
    · rw [hw i j (by omega),ih j a.symm]
    · rw [before g n j a,before h n j (by rw [←hd]; exact a),mul_zero,mul_zero]
#print axioms before
#print axioms first
#print axioms onset
#print axioms invariant
end Onset
