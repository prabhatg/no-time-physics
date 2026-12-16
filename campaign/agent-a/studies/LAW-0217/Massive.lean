import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Massive
variable {Ω : Type*} [MeasurableSpace Ω]

theorem channel (q t : ℝ) (hq : 0<q) (ht : 0≤t) :
    q*(t^2-q*(t^2/(q+t))) = t^3*(q/(q+t)) := by
  field_simp
  ring

theorem residual (μ : Measure Ω) (t : Ω → ℝ)
    (ht : ∀ x, 0≤t x)
    (i : Integrable (fun x => t x^2) μ)
    (j : Integrable (fun x => t x^3) μ)
    (k : ∀ q : ℝ, 0<q → Integrable (fun x => t x^2/(q+t x)) μ) :
    Tendsto (fun q : ℝ => q*((∫ x, t x^2 ∂μ) - q*(∫ x, t x^2/(q+t x) ∂μ)))
      atTop (𝓝 (∫ x, t x^3 ∂μ)) := by
  let f := fun q x => q*(t x^2-q*(t x^2/(q+t x)))
  have h : Tendsto (fun q => ∫ x, f q x ∂μ) atTop (𝓝 (∫ x, t x^3 ∂μ)) := by
    refine tendsto_integral_filter_of_dominated_convergence
      (F:=f) (fun x => t x^3) ?_ ?_ j ?_
    · filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
      exact ((i.sub ((k q hq).const_mul q)).const_mul q).aestronglyMeasurable
    · filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
      filter_upwards with x
      have a := ht x
      dsimp [f]
      rw [channel _ _ hq a, abs_of_nonneg (by positivity)]
      exact mul_le_of_le_one_right (by positivity) ((div_le_one (by positivity)).mpr (by linarith))
    filter_upwards with x
    have hz : Tendsto (fun q : ℝ => t x/q) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
    have he := (hz.const_add 1).inv₀ (by norm_num)
    simp only [add_zero,inv_one] at he
    have ha := he.const_mul (t x^3)
    rw [mul_one] at ha
    apply ha.congr'
    filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
    dsimp [f]
    rw [channel _ _ hq (ht x)]
    have a := ht x
    field_simp
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
  dsimp [f]
  rw [integral_const_mul, integral_sub i ((k q hq).const_mul q),integral_const_mul]

theorem lower (μ : Measure Ω) (t : Ω → ℝ)
    (ht : ∀ x, 0≤t x) (i : Integrable t μ)
    (j : Integrable (fun x => t x^2) μ)
    (k : Integrable (fun x => t x^3) μ)
    (pos : 0 < ∫ x, t x ∂μ) :
    (∫ x, t x^2 ∂μ)^2 ≤ (∫ x, t x ∂μ)*(∫ x, t x^3 ∂μ) := by
  let A := ∫ x, t x ∂μ
  let B := ∫ x, t x^2 ∂μ
  have h := integral_mono (j.const_mul (2*A*B)) ((k.const_mul (A^2)).add (i.const_mul (B^2)))
    (show ∀ x, 2*A*B*t x^2 ≤ A^2*t x^3+B^2*t x from by
      intro x
      nlinarith [mul_nonneg (ht x) (sq_nonneg (A*t x-B))])
  simp only [Pi.add_apply] at h
  rw [integral_const_mul,integral_add (k.const_mul _) (i.const_mul _),
    integral_const_mul,integral_const_mul] at h
  unfold A B at h
  apply le_of_mul_le_mul_left _ pos
  linarith
theorem gap (q s : ℝ) (_hq : 0 < q) (hs : 0 < s)
    (h : 1/2 ≤ s) : Real.sqrt q / 2 ≤ Real.sqrt q * Real.sqrt s := by
  have : 1/2 ≤ Real.sqrt s := by nlinarith [Real.sq_sqrt hs.le, Real.sqrt_nonneg s]
  nlinarith [mul_le_mul_of_nonneg_left this (Real.sqrt_nonneg q)]
#print axioms channel
#print axioms residual
#print axioms lower
end Massive
