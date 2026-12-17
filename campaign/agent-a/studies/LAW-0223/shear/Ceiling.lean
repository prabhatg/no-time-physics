import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Ceiling
-- If the paired numerator crosses its mean once, any positive mass lowers the ratio.
theorem tilt (μ : Measure ℝ) [IsProbabilityMeasure μ] (f w : ℝ → ℝ)
    (i : Integrable f μ) (j : Integrable w μ)
    (k : Integrable (fun t => f t * w t) μ)
    (r : ℝ) (hw : Antitone w)
    (hr : ∀ᵐ t ∂μ, (t ≤ r ∧ f t ≤ ∫ z, f z ∂μ) ∨
      (r ≤ t ∧ (∫ z, f z ∂μ) ≤ f t)) :
    (∫ t, f t*w t ∂μ) ≤ (∫ t, f t ∂μ)*(∫ t, w t ∂μ) := by
  let m := ∫ z, f z ∂μ
  have h (t : ℝ) (u : (t ≤ r ∧ f t ≤ m) ∨ (r ≤ t ∧ m ≤ f t)) :
      f t*w t + m*w r ≤ f t*w r + m*w t := by
    rcases u with ⟨a,b⟩|⟨a,b⟩
    · nlinarith [mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr (hw a))]
    · nlinarith [mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr (hw a))]
  have u := integral_mono_ae (k.add (integrable_const (m*w r)))
    ((i.mul_const (w r)).add (j.const_mul m)) (hr.mono h)
  simp only [Pi.add_apply] at u
  rw [integral_add k (integrable_const _), integral_add (i.mul_const _) (j.const_mul _),
    integral_mul_const, integral_const_mul] at u
  simp [m] at u
  rw [integral_mul_const] at u
  linarith

theorem scale (n j ξ : ℝ) (p : 0<j) (h : 0<1-6*ξ) :
    n/((1-6*ξ)*j/3) = 3*(n/j)/(1-6*ξ) := by
  field_simp
  ring

theorem bound (n j ξ c : ℝ) (p : 0<j) (h : 0<1-6*ξ)
    (k : n ≤ c*j) :
    n/((1-6*ξ)*j/3) ≤ 3*c/(1-6*ξ) := by
  rw [scale n j ξ p h]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
    ((div_le_iff₀ p).mpr k) (by norm_num)) h.le

theorem vector (f t u : ℝ) :
    t + (-2)*(f-1) - 1 - u*f/2 = t-2*f+1-u*f/2 ∧
    (1/3:ℝ)-2*1+1 = -2/3 ∧ (-1/30:ℝ)+2/6-1/2= -6/30 := by
  constructor
  · ring
  norm_num

theorem small (p n : ℝ) (ha : 387/1000 < p) (hb : -63/10000 < n) :
    0 < p/55 + n := by linarith

#print axioms tilt
#print axioms scale
#print axioms bound
#print axioms vector
#print axioms small
end Ceiling
