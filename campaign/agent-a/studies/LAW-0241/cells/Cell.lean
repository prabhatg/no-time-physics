import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Cell

theorem curvatureRatio (f d n : ℝ) (hd : 6*d = f)
    (hn : n = 4*(d/5 - d)) : 16*d = -5*n ∧ 15*n = -8*f := by
  constructor <;> linarith

theorem sumInverse (d n : ℕ → ℝ) (h : ∀ j, n j = 4*(d (j+1) - d j))
    (k : ℕ) : (∑ j ∈ Finset.range k, n j) = 4*(d k - d 0) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih, h k]
    ring

theorem inverseError (d n : ℕ → ℝ) (h : ∀ j, n j = 4*(d (j+1) - d j))
    (k : ℕ) (b r c : ℝ) (ht : -b ≤ d k-c ∧ d k-c ≤ b)
    (hr : r = -(∑ j ∈ Finset.range k, n j)/4) :
    -b ≤ d 0-c-r ∧ d 0-c-r ≤ b := by
  rw [sumInverse d n h k] at hr
  constructor <;> linarith [ht.1,ht.2]

theorem repeatedBound (d : ℕ → ℝ) (h : ∀ j, 5*d (j+1) ≤ d j)
    (k : ℕ) : 5^k*d k ≤ d 0 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, mul_assoc]
    exact le_trans (mul_le_mul_of_nonneg_left (h k)
      (pow_nonneg (show (0 : ℝ) ≤ 5 by linarith) k)) ih

theorem nuisance (e f a b : ℝ) (he : 0 < e) (hf : f = e)
    (h : e*a = f*b) : a=b := by
  rw [hf] at h
  exact mul_left_cancel₀ (ne_of_gt he) h

theorem arbitraryThinning (a b : ℝ) (ha : 0 < a) (hb : a < b) :
    ∃ r : ℝ, 0 < r ∧ r < 1 ∧ r*b = a := by
  have hx : 0 < b := by linarith
  exact ⟨a/b, div_pos ha hx, (div_lt_one hx).mpr hb, div_mul_cancel₀ a hx.ne'⟩

#print axioms curvatureRatio
#print axioms sumInverse
#print axioms inverseError
#print axioms repeatedBound
#print axioms nuisance
#print axioms arbitraryThinning
end Cell
