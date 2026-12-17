import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Active

open Real

theorem affine (a b j : ℝ) :
    (a+b*(j-1)) + (a+b*(j+1)) - 2*(a+b*j) = 0 := by ring

theorem echo (u d : ℝ) :
    sin (u-2*d) + sin (u+2*d) - 2*sin u = -4*sin d^2*sin u := by
  rw [sin_sub, sin_add, cos_two_mul]
  linear_combination (4*sin u) * sin_sq_add_cos_sq d

theorem phase (u d : ℝ) :
    sin (u-d)^2 + sin (u+d)^2 = 1 - cos (2*u) * cos (2*d) := by
  rw [sin_sub, sin_add, cos_two_mul, cos_two_mul]
  have hu := sin_sq_add_cos_sq u
  have hd := sin_sq_add_cos_sq d
  linear_combination (2*cos d^2)*hu + (2*cos u^2)*hd

theorem telescope (n : ℕ) (f : ℕ → ℂ) (b : ℝ)
    (h : ∀ i, ‖f i‖ ≤ 1) (g : ∀ i, ‖1-f i‖ ≤ b) :
    ‖1- ∏ i ∈ Finset.range n, f i‖ ≤ (n:ℝ)*b := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, Nat.cast_succ]
    let z := ∏ i ∈ Finset.range n, f i
    have j : 1-z*f n = (1-f n)+(1-z)*f n := by ring
    change ‖1-z*f n‖ ≤ _
    rw [j]
    refine le_trans (norm_add_le _ _) ?_
    rw [norm_mul]
    have k := mul_le_mul_of_nonneg_left (h n) (norm_nonneg (1-z))
    change ‖1-z‖ ≤ _ at ih
    linarith [g n]

theorem distance (r b : ℝ) (hr : 1-r ≤ b) :
    1-r^2 ≤ 2*b := by nlinarith [sq_nonneg (r-1)]

theorem loss (p t : ℝ) (hp : p ≠ 1) :
    p*t^2 + (1-p)*(-(p/(1-p))*t)^2 = p*t^2/(1-p) := by
  have hn : 1-p ≠ 0 := sub_ne_zero.mpr hp.symm
  field_simp
  ring

#print axioms affine
#print axioms echo
#print axioms phase
#print axioms telescope
#print axioms distance
#print axioms loss
end Active
