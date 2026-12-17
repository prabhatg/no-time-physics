import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Pivot

-- q'=u*z*q in x=m t. The radius bounds the scalaron error vector.
theorem coneSpeed (u z q : ℝ) (hu : 0 < u) (hub : u ≤ 0.107)
    (hz : 0.0045 ≤ z) (hq : 0 < q) :
    12*u^2*q^2 < 2*143*q*(u*z*q) := by
  have hh : 12*u < 286*z := by linarith
  nlinarith only [mul_lt_mul_of_pos_right hh (mul_pos hu (pow_pos hq 2))]

theorem inward (δ V F h r c w : ℝ) (hr : 0 < r) (hh : 0 ≤ h)
    (hc : δ^2 + V^2 = r^2) (hf : |F| ≤ c) (hw : c < w) :
    2*δ*V + 2*V*(F-δ-3*h*V) < 2*r*w := by
  have hv : |V| ≤ r := by
    nlinarith [sq_abs V, sq_nonneg δ, abs_nonneg V]
  have ht : V*F < r*w := by
    calc
      V*F ≤ |V*F| := le_abs_self _
      _ = |V| * |F| := abs_mul _ _
      _ ≤ r*c := mul_le_mul hv hf (abs_nonneg _) hr.le
      _ < r*w := mul_lt_mul_of_pos_left hw hr
  nlinarith only [ht, mul_nonneg hh (sq_nonneg V)]

theorem modeSplit (a b l : ℝ) :
    ((3+l)*(a+b)+(l*a-(3+l)*b))=(3+2*l)*a := by ring

theorem noFastPivot (N q s : ℝ) (hn : N ≤ 63) (hq : 0 < q)
    (hs : 0 < s) (hg : Real.log s - Real.log q ≤ 0.038*N)
    (hb : 54 < Real.log (s/q)) : False := by
  rw [Real.log_div hs.ne' hq.ne'] at hb
  linarith

#print axioms coneSpeed
#print axioms inward
#print axioms modeSplit
#print axioms noFastPivot
end Pivot
