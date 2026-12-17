import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Palm

variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
-- Y is exp(-sqrt(q) * first_depth / 2), zero for empty rows.
-- V is local total variation. D bounds q times the response difference.
theorem young (V Y : Ω → ℝ) (D K q r : ℝ)
    (hr : 0 < r) (hy : ∀ w, 0 ≤ Y w)
    (h : D ≤ q * ∫ w, V w * Y w ^ 2 ∂μ)
    (i : Integrable (fun w => V w * Y w ^ 2) μ)
    (j : Integrable (fun w => V w ^ 2 * Y w) μ)
    (k : Integrable (fun w => Y w ^ 3) μ)
    (b : q ^ 2 * (∫ w, Y w ^ 3 ∂μ) ≤ K) :
    2 * r * D ≤ r ^ 2 * (∫ w, V w ^ 2 * Y w ∂μ) + K := by
  have p := integral_mono (i.const_mul (2*r*q))
    ((j.const_mul (r^2)).add (k.const_mul (q^2)))
    (show ∀ w, (2*r*q)*(V w * Y w^2) ≤ r^2*(V w^2*Y w)+q^2*(Y w^3) from by
      intro w
      nlinarith [mul_nonneg (hy w) (sq_nonneg (r*V w - q*Y w))])
  simp only [Pi.add_apply] at p
  rw [integral_const_mul, integral_add (j.const_mul _) (k.const_mul _),
    integral_const_mul, integral_const_mul] at p
  linarith [mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ 2*r)]

theorem small (V : Ω → ℝ) (Y : ℕ → Ω → ℝ)
    (iv : Integrable (fun w => V w^2) μ)
    (meas : ∀ n, AEStronglyMeasurable (fun w => V w ^ 2 * Y n w) μ)
    (bound : ∀ n w, 0 ≤ Y n w ∧ Y n w ≤ 1)
    (ll : ∀ w, Tendsto (fun n => Y n w) atTop (𝓝 0)) :
    Tendsto (fun n => ∫ w, V w ^ 2 * Y n w ∂μ) atTop (𝓝 0) := by
  have e : 0 = ∫ _ : Ω, (0:ℝ) ∂μ := by simp
  rw [e]
  refine tendsto_integral_of_dominated_convergence (F:= fun n w => V w ^ 2 * Y n w)
      (fun w => V w^2) meas iv ?_ ?_
  · intro n
    filter_upwards with w
    have hn := (bound n w).1
    rw [Real.norm_eq_abs, abs_of_nonneg (by positivity)]
    exact mul_le_of_le_one_right (sq_nonneg _) (bound n w).2
  filter_upwards with w
  simpa using (ll w).const_mul (V w ^ 2)

theorem incompatible (L K : ℝ) (D cost : ℕ → ℝ) (hl : 0<L) (hk : 0≤K)
    (gravity : ∀ n, L ≤ D n)
    (u : ∀ n (r : ℝ), 0<r → 2*r*D n ≤ r^2 * cost n + K)
    (lim : Tendsto cost atTop (𝓝 0)) : False := by
  let r := (K+1)/L
  have hr : 0<r := by unfold r; positivity
  have h := ge_of_tendsto ((lim.const_mul (r^2)).add_const K)
    (Eventually.of_forall (fun n =>
      le_trans (mul_le_mul_of_nonneg_left (gravity n) (by positivity : 0≤2*r)) (u n r hr)))
  have a : r * L = K+1 := div_mul_cancel₀ _ hl.ne'
  linarith

#print axioms young
#print axioms small
#print axioms incompatible
end Palm
