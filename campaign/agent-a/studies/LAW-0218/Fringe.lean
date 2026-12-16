import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real
namespace Fringe

-- v=1-2u/T on the first null sheet in endpoint rest coordinates.
theorem split (j : ℕ) :
    (∫ v in (0:ℝ)..1, (1-v)*v^j) = 1/((j+1:ℝ)*(j+2)) := by
  have h : (fun v : ℝ => (1-v)*v^j) = fun v => v^j-v^(j+1) := by
    funext v
    ring
  rw [h,intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop),integral_pow,integral_pow]
  simp
  field_simp
  ring

theorem two : (∫ t : ℝ in -π..π, cos t)/(2*π) = 0 := by
  rw [integral_cos,sin_neg,sin_pi]
  simp

theorem three : (2/π^2)*(∫ t : ℝ in (0:ℝ)..π, sin t) = 4/π^2 := by
  rw [integral_sin,cos_zero,cos_pi]
  ring

theorem distinguish (a b c e x y : ℝ) (hx : |x| ≤ e*a)
    (hy : b-c-e*a ≤ y) (strong : 2*e*a+c < b) : x < y := by
  linarith [(abs_le.mp hx).2]

#print axioms split
#print axioms two
#print axioms three
#print axioms distinguish
end Fringe
