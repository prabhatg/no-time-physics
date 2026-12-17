import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
namespace Radiation
-- The ordinary light components contribute exactly B to g and gs.
-- Other components in a thermal gas have nonnegative pressure.
theorem entropy (B g s : ℝ) (b : 0<B) (h : B≤g) (p : 3*g+B≤4*s) :
    g^3*B ≤ s^4 := by
  have hg := lt_of_lt_of_le b h
  have v : 0≤(g-B)^2*(81*g^2+14*g*B+B^2) := by positivity
  have w : 0≤(4*s)^2 + (3*g+B)^2 := by positivity
  have t : 0≤4*s+(3*g+B) := by linarith
  have r := mul_nonneg (mul_nonneg (sub_nonneg.mpr p) t) w
  linear_combination (1/256)*r + (1/256)*v
end Radiation
#print axioms Radiation.entropy
