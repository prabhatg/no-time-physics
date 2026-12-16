import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
open MeasureTheory Filter Topology
namespace Tail
noncomputable section
def H (t q : ℝ) := q*t/(q+t)
theorem atom (t q : ℝ) (ht : 0 ≤ t) (hq : 0 < q) :
    q*(H t (2*q)-H t q) = t^2/((2+t/q)*(1+t/q)) := by
  unfold H
  field_simp
  ring

variable {Ω : Type*} [MeasurableSpace Ω]
theorem matter (μ : Measure Ω) (t : Ω → ℝ) (ht : ∀ x, 0 ≤ t x)
    (hi : Integrable (fun x => (t x)^2) μ)
    (hm : ∀ q : ℝ, 0 < q → Integrable (fun x => H (t x) q) μ) :
    Tendsto (fun q : ℝ => q*((∫ x, H (t x) (2*q) ∂μ) - ∫ x, H (t x) q ∂μ))
      atTop (𝓝 ((∫ x, (t x)^2 ∂μ)/2)) := by
  rw [← integral_div]
  let F := fun q x => q*(H (t x) (2*q)-H (t x) q)
  have h : Tendsto (fun q => ∫ x, F q x ∂μ) atTop (𝓝 (∫ x, (t x)^2/2 ∂μ)) := by
    refine tendsto_integral_filter_of_dominated_convergence
      (F := F) (fun x => (t x)^2) ?_ ?_ hi ?_
    · filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
      exact (((hm _ (by positivity : 0<2*q)).sub (hm q hq)).const_mul q).aestronglyMeasurable
    · filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
      filter_upwards with x
      dsimp [F]
      rw [atom _ _ (ht x) hq]
      have htq := div_nonneg (ht x) hq.le
      rw [abs_of_nonneg (by positivity)]
      apply div_le_self (sq_nonneg _)
      nlinarith
    filter_upwards with x
    have hz : Tendsto (fun q : ℝ => t x/q) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
    have hh := (tendsto_const_nhds (x:=(t x)^2)).div
      ((hz.const_add 2).mul (hz.const_add 1)) (by norm_num)
    apply Tendsto.congr' _ (by simpa using hh : Tendsto
      (fun q => (t x)^2/((2+t x/q)*(1+t x/q))) atTop (𝓝 ((t x)^2/2)))
    filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
    exact (atom _ _ (ht x) hq).symm
  refine h.congr' ?_
  filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
  dsimp [F]
  rw [integral_const_mul, integral_sub (hm _ (by positivity)) (hm _ hq)]

theorem strict (μ : Measure Ω) (t : Ω → ℝ)
    (hi : Integrable (fun x => (t x)^2) μ) (hs : ¬ t =ᵐ[μ] 0) :
    0 < (∫ x, (t x)^2 ∂μ)/2 := by
  apply half_pos
  refine lt_of_le_of_ne (integral_nonneg (fun x => sq_nonneg _)) ?_
  intro h
  apply hs
  filter_upwards [(integral_eq_zero_iff_of_nonneg (fun x => sq_nonneg (t x)) hi).mp h.symm] with x hx
  exact sq_eq_zero_iff.mp hx

theorem bounded (D : ℝ → ℝ) (C : ℝ) (h : ∀ q : ℝ, 0<q → |D q| ≤ C/q^2) :
    Tendsto (fun q => q*(D q-D (2*q))) atTop (𝓝 0) := by
  apply squeeze_zero_norm' _ (tendsto_const_nhds.div_atTop tendsto_id :
    Tendsto (fun q : ℝ => (5*C/4)/q) atTop (𝓝 0))
  filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
  rw [Real.norm_eq_abs,abs_mul,abs_of_pos hq]
  apply le_trans (mul_le_mul_of_nonneg_left ((abs_sub _ _).trans
    (add_le_add (h q hq) (h (2*q) (by positivity)))) hq.le)
  exact le_of_eq (by field_simp; ring)
#print axioms matter
#print axioms bounded
#print axioms strict
end
end Tail
