import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
open Real
namespace Angle

theorem base : (∫ x in (0:ℝ)..π, x) = π^2/2 := by
  rw [integral_id]
  ring

theorem cosine : (∫ x in (0:ℝ)..π, -(x*cos x)) = 2 := by
  have deriv : ∀ x ∈ Set.uIcc (0:ℝ) π,
      HasDerivAt (fun u => -(u*sin u+cos u)) (-(x*cos x)) x := by
    intro x _
    convert (((hasDerivAt_id' x).mul (hasDerivAt_sin x)).add (hasDerivAt_cos x)).neg using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt deriv (by apply Continuous.intervalIntegrable; fun_prop)]
  simp
  ring

theorem correction :
    (∫ x in (0:ℝ)..π, (x - -(x*cos x))/2) = π^2/4-1 := by
  rw [intervalIntegral.integral_div, intervalIntegral.integral_sub, base, cosine]
  · ring
  all_goals apply Continuous.intervalIntegrable; fun_prop

#print axioms base
#print axioms cosine
#print axioms correction
end Angle
