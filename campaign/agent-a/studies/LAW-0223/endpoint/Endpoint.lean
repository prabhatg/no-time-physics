import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Real MeasureTheory
namespace Endpoint

theorem cap (e : ℝ) (he : 0 ≤ e) :
    (∫ x in (0:ℝ)..e, 6*x*(1-x)) = 3*e^2-2*e^3 ∧
    3*e^2-2*e^3 ≤ 3*e^2 := by
  constructor
  · have a : IntervalIntegrable (fun x : ℝ => 6*x) MeasureTheory.volume 0 e :=
      (continuous_const.mul continuous_id).intervalIntegrable _ _
    have b : IntervalIntegrable (fun x : ℝ => 6*x^2) MeasureTheory.volume 0 e :=
      (continuous_const.mul (continuous_id.pow 2)).intervalIntegrable _ _
    simp_rw [show (fun x : ℝ => 6*x*(1-x))=(fun x => 6*x - 6*x^2) by funext x;ring]
    rw [intervalIntegral.integral_sub a b,intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul, integral_id, integral_pow]
    ring
  · linarith [pow_nonneg he 3]

theorem normalization {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    (h : Ω → ℝ) (hp : ∀ x, 0 ≤ h x) (hl : ∀ x, h x ≤ 1) (ih : Integrable h μ)
    (w : ℝ) (hw : ∫ x, h x ∂μ = w) (pw : 0<w) :
    (∫ x, |h x / w - 1| ∂μ) ≤ 2*(1-w) := by
  have hw1 : w≤1 := by
    rw [← hw]
    simpa using (integral_mono ih (integrable_const (1:ℝ)) hl)
  have e : ∀ x, |h x / w - 1| ≤ (h x / w - h x)+(1-h x) := by
    intro x
    have h1 : h x ≤ h x / w := (le_div_iff₀ pw).mpr (mul_le_of_le_one_right (hp x) hw1)
    rw [abs_le]
    constructor <;> linarith [hl x]
  have p := integral_mono (((ih.div_const w).sub (integrable_const (1:ℝ))).abs)
    (((ih.div_const w).sub ih).add ((integrable_const 1).sub ih)) e
  simp only [Pi.add_apply,Pi.sub_apply] at p
  erw [integral_add ((ih.div_const w).sub ih) ((integrable_const 1).sub ih),
      integral_sub (ih.div_const w) ih, integral_sub (integrable_const 1) ih,
      integral_div, hw, div_self pw.ne',integral_const] at p
  simp [Measure.real] at p
  linarith

theorem transfer {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
    (successA successB agree : Set Ω)
    (mb : MeasurableSet successB)
    (excl : ∀ x, x∈agree → x∈successA → x∉successB) :
    μ.real successA + μ.real successB ≤ 1 + μ.real (agreeᶜ) := by
  have sub : successA ∩ successB ⊆ agreeᶜ := by
    intro x hx h
    exact excl x h hx.1 hx.2
  have t := measureReal_union_add_inter (μ := μ) (s := successA) mb
  have p := measureReal_mono sub (μ := μ)
  have q := measureReal_le_one (μ := μ) (s := successA ∪ successB)
  linarith

theorem profile (z : ℝ) (p : 0≤z) (q : z≤1) :
    12*((1-z)*(1/32+z))^2 < (31/32:ℝ)^2 := by
  have w : 0 ≤ (1-z)*(1/32+z) :=
    mul_nonneg (by linarith) (by linarith)
  have e : (1-z)*(1/32+z) ≤ 1089/4096 := by
    nlinarith [sq_nonneg (z-31/64)]
  nlinarith

#print axioms cap
#print axioms normalization
#print axioms transfer
#print axioms profile
end Endpoint

namespace Endpoint
-- An estimate may have either sign. Allow arbitrary coupled readings.
theorem cost {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}
    (x y hit : Ω → ℝ) (ix : Integrable x μ) (iy : Integrable y μ)
    (iq : Integrable (fun i => x i^2) μ) (ir : Integrable (fun i => y i^2) μ)
    (ih : Integrable hit μ)
    (same : ∀ i, (x i = y i ∧ hit i = 0) ∨ hit i = 1)
    (δ : ℝ) (pd : 0 < δ) (bound : (∫ i, hit i ∂μ) ≤ δ) :
    ((∫ i, x i ∂μ) - (∫ i, y i ∂μ))^2 ≤
    2*δ*((∫ i, x i^2 ∂μ) + (∫ i, y i^2 ∂μ)) := by
  let m := (∫ i, x i ∂μ) - (∫ i, y i ∂μ)
  have p (i : Ω) : 2*m*δ*(x i - y i) - m^2*hit i ≤ 2*δ^2*(x i^2+y i^2) := by
    rcases same i with ⟨e,t⟩ | t
    · rw [e,t]
      nlinarith [sq_nonneg (δ*y i)]
    · rw [t]
      nlinarith [sq_nonneg (δ*(x i-y i)-m),sq_nonneg (δ*(x i+y i))]
  have q := integral_mono ((((ix.sub iy).const_mul (2*m*δ))).sub (ih.const_mul (m^2)))
    ((iq.add ir).const_mul (2*δ^2)) p
  simp only [Pi.add_apply,Pi.sub_apply] at q
  erw [integral_sub ((ix.sub iy).const_mul (2*m*δ)) (ih.const_mul (m^2)),
    integral_const_mul,integral_const_mul,integral_const_mul,integral_sub ix iy,
    integral_add iq ir] at q
  change m^2 ≤ _
  apply le_of_mul_le_mul_left _ pd
  change 2*m*δ*m - m^2*(∫ i, hit i ∂μ) ≤ _ at q
  linarith [mul_le_mul_of_nonneg_left bound (sq_nonneg m)]
#print axioms cost
end Endpoint
