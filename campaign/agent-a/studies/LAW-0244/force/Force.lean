import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Gap
-- Profiling a unit-penalty shared coordinate over a three-component observation.
theorem shift (a b c x y z u : ℝ) :
    (a-u*x)^2+(b-u*y)^2+(c-u*z)^2+u^2 =
    (a^2+b^2+c^2)-2*u*(a*x+b*y+c*z)+(1+x^2+y^2+z^2)*u^2 := by ring

theorem optimum (q r C t u : ℝ) (h : q*t=r) :
    C-2*u*r+q*u^2 = C-r*t+q*(u-t)^2 := by rw [←h]; ring

theorem cannotImprove (q r C t u : ℝ) (h : q*t=r) (hq : q ≥ 0) :
    C-r*t ≤ C-2*u*r+q*u^2 := by
  rw [optimum q r C t u h]
  exact le_add_of_nonneg_right (mul_nonneg hq (sq_nonneg _))

-- Surviving shape after calibration-free projection in three harmonics.
theorem residual (a b c x y z : ℝ) :
    (a^2+b^2+c^2)*(x^2+y^2+z^2)-(a*x+b*y+c*z)^2 =
    (a*y-b*x)^2+(b*z-c*y)^2+(c*x-a*z)^2 := by ring

theorem gapRival (a x u r : ℝ) :
    a+(u+r)*x-r*x = a+u*x := by ring

theorem orthogonal (a b c x y z u : ℝ) :
    (a-u*x)*y-(b-u*y)*x = a*y-b*x ∧
    (c-u*z)*x-(a-u*x)*z = c*x-a*z := by constructor <;> ring

end Gap
#print axioms Gap.shift
#print axioms Gap.optimum
#print axioms Gap.cannotImprove
#print axioms Gap.residual
#print axioms Gap.gapRival
#print axioms Gap.orthogonal
