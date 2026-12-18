import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Spectral
open Finset
-- Z contains the sample nodes, J the poles. The witness H is supplied.
theorem dual {ι κ : Type} (J : Finset ι) (Z : Finset κ)
    (c : ι → ℝ) (t : ι → ℝ) (z a : κ → ℝ) (d ε : ℝ)
    (wave : ∑ j ∈ J, c j = 0)
    (witness : ∀ j ∈ J, |d + ∑ i ∈ Z, a i / (z i + t j)| ≤ 1)
    (target : ∀ i ∈ Z, |1 / (z i)^2 - ∑ j ∈ J, c j / (z i + t j)| ≤ ε / (z i)^2) :
    (∑ i ∈ Z, a i / (z i)^2) - ε * (∑ i ∈ Z, |a i| / (z i)^2)
        ≤ ∑ j ∈ J, |c j| := by
  let r (i : κ) := ∑ j ∈ J, c j / (z i + t j)
  calc
    _ ≤ ∑ i ∈ Z, a i * r i := by
      rw [mul_sum, ← sum_sub_distrib]
      refine sum_le_sum ?_
      intro i hi
      have h : a i * (1 / (z i)^2 - r i) ≤ |a i| * (ε / (z i)^2) := by
        apply le_trans (le_abs_self _)
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_left (target i hi) (abs_nonneg _)
      simp only [div_eq_mul_inv] at *
      linarith
    _ = ∑ j ∈ J, c j * (d + ∑ i ∈ Z, a i / (z i + t j)) := by
      simp only [r, mul_add, sum_add_distrib, ← sum_mul, wave, zero_mul, zero_add, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro i _
      ring
    _ ≤ _ := by
      refine sum_le_sum ?_
      intro j hj
      apply le_trans (le_abs_self _)
      rw [abs_mul]
      exact mul_le_of_le_one_right (abs_nonneg _) (witness j hj)

theorem twopole (z m : ℝ) (hz : 0 < z) (hm : 0 < m) :
    1 - z^2 * ((1/z - 1/(z+m))/m) = m/(z+m) := by
  have hp : 0 < z+m := by linarith
  field_simp
  ring

theorem peak (x y g : ℝ) :
    2*g*(x*y) ≤ (g*x)^2+y^2 := by nlinarith [sq_nonneg (g*x-y)]
end Spectral
#print axioms Spectral.dual
#print axioms Spectral.twopole
#print axioms Spectral.peak
