import Mathlib.MeasureTheory.Measure.MeasureSpace
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open MeasureTheory
open scoped ENNReal
namespace Lines

theorem exactNull (a b m : ℤ) :
    (a^2+b^2+m^2)^2 = (2*a*m)^2+(2*b*m)^2+(m^2-a^2-b^2)^2 := by ring

theorem defect (u v a b m : ℝ) :
    (1+u^2+v^2)*(a^2+b^2+m^2) -
    (2*u*(2*a*m)+2*v*(2*b*m)+(1-u^2-v^2)*(m^2-a^2-b^2)) =
    2*((m*u-a)^2+(m*v-b)^2) := by ring

-- Uniform in the direction net. The sites for a given direction are distinct,
-- but different directions and different net orders can reuse sites.
theorem uniform {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (E : ℕ → Set Ω) (C h : ℝ) (hC : 0≤C) (hp : 0<h) (hu : h≤1)
    (miss : ∀ n, μ (E n) ≤ ENNReal.ofReal (C*((n:ℝ)^18*(1-h)^n))) :
    ∀ᵐ x ∂μ, {n | x ∈ E n}.Finite := by
  have h0 : 0 ≤ 1-h := by linarith
  have h1 : ‖1-h‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg h0]; linarith
  have hs := (summable_pow_mul_geometric_of_norm_lt_one 18 h1).mul_left C
  apply ae_finite_setOf_mem
  apply ne_top_of_le_ne_top _ (ENNReal.tsum_le_tsum miss)
  rw [← ENNReal.ofReal_tsum_of_nonneg (fun n => by positivity) hs]
  exact ENNReal.ofReal_ne_top

-- Recovered by counting integer levels of four independent null directions.
theorem metric (t x y z : ℤ) :
    4*(t^2-x^2-y^2-z^2) =
    4*(t+x)*(t-x) - ((t+x)+(t-x)-2*(t-y))^2 - ((t+x)+(t-x)-2*(t-z))^2 := by ring

#print axioms exactNull
#print axioms defect
#print axioms uniform
#print axioms metric
end Lines
