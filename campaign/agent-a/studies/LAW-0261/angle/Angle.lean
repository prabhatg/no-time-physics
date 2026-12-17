import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Angle
theorem drag (v k : ℝ) (hk : 0 ≤ k) : -k*v^2 ≤ 0 := by
  nlinarith [mul_nonneg hk (sq_nonneg v)]
theorem energy (v k g : ℝ) : v*(-g-k*v)+g*v= -k*v^2 := by ring
theorem growth (s a v p : ℝ) (h : 5*s ≤ 6*p) :
    5*s ≤ 6*((p-a*v)+a*v) := by linarith
theorem recurrence (k a d c : ℝ) (r : 6*(2*k)*(2*k-1+a)*d=5*c) :
    6*(2*k*(2*k-1)*d+a*2*k*d)=5*c := by
  rw [←r]
  ring
theorem threshold (s p r : ℝ) (h : 969*s^2 ≤ 31*p)
   (m : r^2 ≤ s^2) : 969*r^2 ≤ 31*p := by linarith
theorem invertTop (t : ℝ) :
    4*t - (4*t)^3 / 12 = (4/3)*(3*t-4*t^3) := by ring
theorem flat (u : ℝ) : 4/3-(u-u^3/12)=(2-u)^2*(4+u)/12 := by ring
theorem flatForce (u : ℝ) : 1-u^2/4=(2-u)*(2+u)/4 := by ring
theorem quartic (x b : ℝ) : (x^2*b)-(x^2*b)^3/12 = x^2*b-x^6*(b^3/12) := by ring
end Angle
#print axioms Angle.drag
#print axioms Angle.energy
#print axioms Angle.growth
#print axioms Angle.recurrence
#print axioms Angle.threshold
#print axioms Angle.invertTop
#print axioms Angle.flat
#print axioms Angle.flatForce
#print axioms Angle.quartic
