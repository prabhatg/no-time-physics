import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Radiation
variable {ι : Type} (F : Finset ι)

theorem spectral_gap (k P : ι → ℝ) (outside : ∀ i ∈ F, 8 ≤ 4*k i*(k i+1))
    (pos : ∀ i ∈ F, 0 ≤ P i) :
    8 * ∑ i ∈ F, P i ≤ ∑ i ∈ F, 4*k i*(k i+1)*P i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (outside i hi) (pos i hi)

theorem integer_gap (n : ℤ) (h : n ≠ -1) (g : n ≠ 0) : 8 ≤ 4*n*(n+1) := by
  by_cases a : n ≥ 1
  · nlinarith
  · have b : n ≤ -2 := by omega
    nlinarith

theorem variance (p r : ι → ℝ) (m : ℝ) (w : ∑ i ∈ F, p i = 1)
    (h : ∑ i ∈ F, p i*r i = m) :
    ∑ i ∈ F, p i*(r i-m)^2 = (∑ i ∈ F, p i*(r i)^2)-m^2 := by
  calc
    _ = ∑ i ∈ F, (p i*(r i)^2 - 2*m*(p i*r i) + m^2*p i) := by
      apply Finset.sum_congr rfl
      intros
      ring
    _ = _ := by rw [Finset.sum_add_distrib, Finset.sum_sub_distrib,
                      ← Finset.mul_sum, ← Finset.mul_sum, w, h]; ring

theorem mixture (p r D : ι → ℝ) (m : ℝ) (w : ∑ i ∈ F, p i = 1)
    (h : ∑ i ∈ F, p i*r i = m) :
    (∑ i ∈ F, p i*D i) - (m^2-1) =
    (∑ i ∈ F, p i*(D i-(r i^2-1))) + ∑ i ∈ F, p i*(r i-m)^2 := by
  rw [variance F p r m w h]
  simp only [mul_sub,mul_one,Finset.sum_sub_distrib,w]
  ring

variable (a b c d w x y z : ℝ)
theorem split : w*x^2+(1-w)*y^2-(w*x+(1-w)*y)^2 = w*(1-w)*(x-y)^2 := by ring
theorem stress_flux :
    (w*x^2+(1-w)*y^2-(w*x+(1-w)*y)^2)*(a-b)^2 =
    (w*a^2+(1-w)*b^2-(w*a+(1-w)*b)^2)*(x-y)^2 := by ring
theorem line_circle (h : d=a-1) : c*d-c*(a-1)=0 := by rw [h];ring
theorem excess (h : 1 ≤ a) (g : a-1 ≤ d) : 0 ≤ d := by linarith
theorem thermostat : c*(d+z*(a-1))-c*d=z*c*(a-1) := by ring
theorem hidden_alias : c*(d+z*(a-1))+b*d = c*(d+z*(a-1))+b*(a-1)+b*(d-a+1) := by ring
theorem energy_bound (h : 0 ≤ c) (g : a-1 ≤ d) : c*(a-1) ≤ c*d :=
  mul_le_mul_of_nonneg_left g h
theorem boost (h : a*d-b*c=1) :
    (a*a+b*b+c*c+d*d)/2-1 = ((a-d)^2+(b+c)^2)/2 := by
  linear_combination h
theorem double_boost (h : x^2-y^2=1) : x^2+y^2=2*x^2-1 := by linarith
theorem thermal_interpolation (f : ℝ → ℝ) (h : ∀ t, f t = a+b*t) :
    4*f (z/4) = 3*f 0+f z := by simp only [h];ring
end Radiation
#print axioms Radiation.spectral_gap
#print axioms Radiation.integer_gap
#print axioms Radiation.variance
#print axioms Radiation.mixture
#print axioms Radiation.split
#print axioms Radiation.stress_flux
#print axioms Radiation.line_circle
#print axioms Radiation.excess
#print axioms Radiation.thermostat
#print axioms Radiation.hidden_alias
#print axioms Radiation.energy_bound
#print axioms Radiation.boost
#print axioms Radiation.double_boost
#print axioms Radiation.thermal_interpolation
