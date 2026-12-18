import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Gauss
-- A and B are plasma frequencies squared. K is k². a,b are sound speeds squared.
theorem static_det (A B K a b : ℝ) :
    (A+K*a)*(B+K*b)-A*B = K*(A*b+B*a+K*a*b) := by ring
theorem cold_failure (A B K a : ℝ) (p : 0 < K) (q : 0 < B) (r : a < 0) :
    (A+K*a)*B-A*B < 0 := by
  rw [show (A+K*a)*B-A*B = K*B*a by ring]
  exact mul_neg_of_pos_of_neg (mul_pos p q) r
-- A=B*r where r=mu_minus/mu_plus.
theorem cost (B K r a b : ℝ) (q : 0 < B) (p : 0 < K)
    (neg : a < 0) (pos : 0 ≤ b) (c : b ≤ 1) (pr : 0 < r)
    (safe : 0 ≤ (B*r+K*a)*(B+K*b)-B*r*B) : -a ≤ r := by
  rw [static_det] at safe
  by_contra! h
  have u : r*b+a < 0 := by nlinarith
  have v := mul_neg_of_pos_of_neg q u
  have w := mul_nonpos_of_nonpos_of_nonneg (mul_neg_of_pos_of_neg p neg).le pos
  have z : B*r*b+B*a+K*a*b < 0 := by linarith
  exact (not_lt.mpr safe) (mul_neg_of_pos_of_neg p z)
theorem marker (y t x : ℝ) (t0 : 0 ≤ t) (late : 1+2*t < y)
    (branch : 2*(y-t)*x=1+y) :
    0 < x ∧ x < 1 ∧ 0 < 2*(1+y)-3*(y-t)*x ∧
    -(y-t)*x = - (2*(1+y)-3*(y-t)*x) := by
  have d : 0 < 2*(y-t) := by linarith
  constructor
  · by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos d.le h]
  refine ⟨?_, by linarith, by linarith⟩
  by_contra! h
  linarith [mul_le_mul_of_nonneg_left h d.le]
end Gauss
#print axioms Gauss.static_det
#print axioms Gauss.cold_failure
#print axioms Gauss.cost
#print axioms Gauss.marker
