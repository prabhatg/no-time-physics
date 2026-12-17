import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Trigger

-- z is the linear curvature perturbation.
theorem localSlope (a z : ℝ) (ha : a ≠ 0) (hz : 1-a*z ≠ 0) :
    HasDerivAt (fun t : ℝ => -Real.log (1-a*t)/a) (1/(1-a*z)) z := by
  have h := (((((hasDerivAt_id' z).const_mul a).const_sub 1).log hz).neg.div_const a)
  convert h using 1
  field_simp

-- Taylor coefficients of the primitive through the cubic term.
theorem cubic (a z : ℝ) :
    (1-a*z)*(1+2*(a/2)*z+3*(a^2/3)*z^2) = 1-a^3*z^3 := by ring

theorem consistency (a : ℝ) :
    (5/6*a)*(3/5)=a/2 ∧ (25/27*a^2)*(9/25)=a^2/3 ∧
    (6/5*(5/6*a))^2=a^2 := by
  constructor
  · ring
  constructor <;> ring

theorem uniformYield (m r d : ℝ) :
    ((m-3*d)-m) - 3/4*((r-4*d)-r) = 0 := by ring

theorem shift (c s t a : ℝ) (hs : 0 < s) (ht : 0 < t) :
    (c-Real.log (s*t))/a - (c-Real.log s)/a = -Real.log t/a := by
  rw [Real.log_mul hs.ne' ht.ne']
  ring

theorem growing (a : ℝ) :
    a^2+3*a-a*(3+a)=0 ∧ (3/2+a)^2=9/4+a*(3+a) := by
  constructor <;> ring

theorem heavy (u : ℝ) (hu : 0 < u) (hs : u ≤ 1/10) :
    9*u^2 < 4 := by
  nlinarith

#print axioms localSlope
#print axioms cubic
#print axioms consistency
#print axioms uniformYield
#print axioms shift
#print axioms growing
#print axioms heavy
end Trigger
