import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Parity
theorem excluded (Z K : ℝ) (h : Z*K = -(Z*K)) (nz : Z ≠ 0) : K = 0 := by
  have h0 : Z*K=0 := by linarith
  exact (mul_eq_zero.mp h0).resolve_left nz
theorem twoFlips (a b c d : ℝ) : (-a)*b*(-c)*d = a*b*c*d := by ring
theorem probe (a b : ℝ) : (-a)*b = -(a*b) := by ring
theorem connected (x y r : ℝ) (hx : x < 0) (hy : y < 0) (hr : r < 1) :
    r*(x*y) - x*y < 0 := by
  have h := mul_lt_mul_of_pos_right hr (mul_pos_of_neg_of_neg hx hy)
  linarith
#print axioms excluded
#print axioms twoFlips
#print axioms probe
#print axioms connected
end Parity
