import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pole
-- Algebra after spelling out the field multiplicities and the TT projections.
theorem anomaly (n : ℝ) :
    3 * n * (6 / 120 + 4 * (1 / 120)) = n / 4 := by ring

theorem TT (x F Bdir Bsc : ℝ)
    (hd : x^2*Bdir = 2*x/3+4*(F-1)+x*(F-1))
    (hs : x^2*Bsc = x/6+F-1) :
    x^2*(Bdir - 4*Bsc) = x*(F-1) := by linarith

theorem noTwo (n₁ n₂ : ℝ) (a : 0 ≤ n₁) (b : n₁ ≤ 1)
    (c : n₂ ≤ 1) (strictCS : 1 < n₁ * n₂) : False := by
  nlinarith [mul_nonneg a (sub_nonneg.mpr c)]

theorem residue (x d : ℝ) (hx : x ≠ 0) (hd : d < 0) :
    1 / (x^2*d) < 0 :=
  div_neg_of_pos_of_neg zero_lt_one (mul_neg_of_pos_of_neg (sq_pos_of_ne_zero hx) hd)
#print axioms anomaly
#print axioms TT
#print axioms noTwo
#print axioms residue
end Pole
