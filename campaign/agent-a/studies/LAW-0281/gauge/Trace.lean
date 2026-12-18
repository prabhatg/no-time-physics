import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TraceGauge

-- Project orthogonally to the equal-intercept line and the SM beta vector.
theorem sumRule (u t : ℝ) :
    115*(6*u+(41/10)*t) - 333*(6*u-(19/6)*t) + 218*(6*u-7*t) = 0 := by ring

theorem incompatible (a b c : ℝ) (ha : a ≤ 60.08) (hb : 28.54 ≤ b)
    (hc : c ≤ 9.56) : 115*a - 333*b + 218*c < 0 := by linarith

-- Vectorlike down quark and lepton doublet, arbitrary nonnegative logs.
theorem aligned (u t x y : ℝ) :
    5*(6*u+(41/10)*t+2/5*x+3/5*y) - 3*(6*u-(19/6)*t+y)
    - 2*(6*u-7*t+x) = 44*t := by ring

theorem alignedFails (a b c t : ℝ) (ha : a ≤ 60.08) (hb : 28.54 ≤ b)
    (hc : 7.39 ≤ c) (ht : 5.5 ≤ t) : 5*a-3*b-2*c < 44*t := by linarith

-- The two fitted thresholds of Q and D must satisfy an exact difference.
theorem qd (u t x y : ℝ) :
    (6*u-(19/6)*t+3*(u+x)) - (6*u-7*t+2*(u+x)+(u+y)) =
    23/6*t+x-y := by ring

#print axioms sumRule
#print axioms incompatible
#print axioms aligned
#print axioms alignedFails
#print axioms qd
end TraceGauge
