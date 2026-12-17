import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Reheat

/-- The internal dust-to-bath source cancels in the total density rate. -/
theorem exchange (d b f g h : ℝ) :
    -(3*h+g)*d + (g*d-h*(4*b-f)) = -h*(3*d+4*b-f) := by ring

/-- At a cold initial bath, q = Y - trace. Its derivative at static
equilibrium is at least the expansion contribution 3 h d. -/
theorem lag (d g h a : ℝ) (hd : 0 < d) (hg : 0 ≤ g) (hh : 0 < h)
    (ha : a ≤ 1) :
    0 < 3*h*d ∧ 3*h*d ≤ (0 - (-(3*h+g)*d + a*(g*d))) := by
  constructor
  · exact mul_pos (mul_pos (by norm_num) hh) hd
  · nlinarith [mul_nonneg (sub_nonneg.mpr ha) (mul_nonneg hg hd.le)]

/-- Moving-equilibrium launch must also satisfy the positive
Friedmann constraint. -/
theorem moving (d b g a h y v : ℝ)
    (hF : (1+y)*h^2+v*h = d+b+y^2/4)
    (hv : v = -(3*h+(1-a)*g)*d) :
    (1+y-3*d)*h^2 = (1-a)*g*d*h+d+b+y^2/4 := by
  rw [hv] at hF
  linarith

theorem information (t u : ℝ) : t^2*u^2-(t*u)^2 = 0 := by ring

end Reheat

#print axioms Reheat.exchange
#print axioms Reheat.lag
#print axioms Reheat.moving
#print axioms Reheat.information
