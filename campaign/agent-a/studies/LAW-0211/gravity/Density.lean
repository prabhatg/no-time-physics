import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
open MeasureTheory

namespace StressRate

-- Finite positive stress or complementary measure.
theorem rationalLower {α : Type} [MeasurableSpace α] (μ : Measure α)
    (t r p P : α → ℝ) (it : Integrable t μ) (ir : Integrable r μ)
    (pos : ∀ x, 0 < P x)
    (h : ∀ x, (t x - r x)*P x = (p x)^2) :
    (∫ x, r x ∂μ) ≤ ∫ x, t x ∂μ := by
  apply integral_mono ir it
  intro x
  apply sub_nonneg.mp
  apply nonneg_of_mul_nonneg_left _ (pos x)
  rw [h x]
  exact sq_nonneg _

-- Total equals matter plus fixed photon. c is the integrated
-- nonnegative complement k J - T, supplied by rationalLower.
theorem interval (matter photon c m1 k u l d : ℝ)
    (hk : 0 ≤ k) (hM : m1 ≤ u) (hc : c = k*m1-matter)
    (hl : l ≤ matter) (hd : d ≤ c) :
    l + photon ≤ matter + photon ∧ matter + photon ≤ k*u-d+photon := by
  constructor
  · linarith
  · linarith only [hc, hd, mul_le_mul_of_nonneg_left hM hk]

-- The monic orthogonal choice minimizes the integrated residual.
theorem optimum {α : Type} [MeasurableSpace α] (μ : Measure α)
    (p d : α → ℝ) (hp : Integrable (fun i => p i ^ 2) μ)
    (hd : Integrable (fun i => d i ^ 2) μ)
    (hpd : Integrable (fun i => p i*d i) μ)
    (orth : (∫ i, p i*d i ∂μ) = 0) :
    (∫ i, p i^2 ∂μ) ≤ ∫ i, (p i + d i)^2 ∂μ := by
  have he : (fun i => (p i + d i)^2) =
      fun i => p i^2 + 2*(p i*d i) + d i^2 := by funext i; ring
  have ih : Integrable (fun i => p i^2 + 2*(p i*d i)) μ := hp.add (hpd.const_mul 2)
  rw [he, integral_add ih hd, integral_add hp (hpd.const_mul 2),
    integral_const_mul, orth, mul_zero, add_zero]
  exact le_add_of_nonneg_right (integral_nonneg (fun i => sq_nonneg _))

-- Even a small mass displacement admits arbitrarily large intensity
-- if the displaced part is completely invisible to the current.
theorem blind (δ t U : ℝ) (h : 0 < δ) :
    ∃ s : ℝ, t < s ∧ U < δ*(s-t) := by
  refine ⟨t+(|U|+1)/δ, ?_, ?_⟩
  · exact lt_add_of_pos_right _ (div_pos (by linarith [abs_nonneg U]) h)
  · rw [add_sub_cancel_left, mul_div_cancel₀ _ h.ne']
    linarith [le_abs_self U]
#print axioms rationalLower
#print axioms interval
#print axioms optimum
#print axioms blind
end StressRate
namespace StressRate
theorem chargeSlack (f b k w : ℝ) (hf : f ≤ 1) (h : k ≤ w*b) :
    k ≤ f*k+w*((1-f)*b) := by
  nlinarith only [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hf)]

theorem dual (f b : ℝ) (hn : 0 ≤ f) (hf : f ≤ 1) : f*b ≤ max b 0 := by
  by_cases h : 0 ≤ b
  · rw [max_eq_left h]
    exact mul_le_of_le_one_left h hf
  · exact (mul_nonpos_of_nonneg_of_nonpos hn (le_of_not_ge h)).trans (le_max_right _ _)
#print axioms chargeSlack
#print axioms dual
end StressRate
