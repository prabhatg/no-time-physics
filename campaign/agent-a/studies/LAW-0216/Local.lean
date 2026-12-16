import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
open MeasureTheory Filter Topology
namespace Local
-- Fixed-frequency joint convergence for all convolution powers
theorem paths {m : ℕ} (f : ℕ → ℝ) (hf : Tendsto f atTop (𝓝 1)) :
    Tendsto (fun n => f n ^ m) atTop (𝓝 1) := by
  simpa using hf.pow m

theorem deficit (t q f : ℝ) (ht : 0≤t) (hq : 0<q) (hf : 0≤f) :
    0 ≤ q*t^2*f/(q+t*f) ∧ q*t^2*f/(q+t*f) ≤ t^2*f := by
  constructor
  · positivity
  rw [div_le_iff₀ (by positivity)]
  nlinarith [show 0≤t^3*f^2 by positivity]

-- Squared-momentum times the difference between two probes.
noncomputable def test (t q f g : ℝ) :=
  q*t^2*f/(q+t*f) - (2*q*t^2*g/(2*q+t*g))/2

theorem high (t : ℝ) (_ht : 0≤t) (q f g : ℕ → ℝ) (hq : Tendsto q atTop atTop)
    (a b : ℝ) (ha : Tendsto f atTop (𝓝 a)) (hb : Tendsto g atTop (𝓝 b)) :
    Tendsto (fun i => test t (q i) (f i) (g i)) atTop (𝓝 (t^2*a - t^2*b/2)) := by
  have single : ∀ (x z : ℕ → ℝ) (c : ℝ), Tendsto x atTop atTop →
      Tendsto z atTop (𝓝 c) →
      Tendsto (fun i => x i*t^2*z i/(x i+t*z i)) atTop (𝓝 (t^2*c)) := by
    intro x z c hx hz
    have e := ((hz.const_mul (t^2)).div
      (((hz.const_mul t).div_atTop hx).const_add 1) (by norm_num))
    simp only [add_zero, div_one] at e
    refine e.congr' ?_
    filter_upwards [hx.eventually (eventually_gt_atTop (0:ℝ))] with i hi
    dsimp
    rw [← mul_div_mul_right _ _ (ne_of_gt hi), add_mul, div_mul_cancel₀ _ (ne_of_gt hi)]
    ring_nf
  have h2 : Tendsto (fun i => 2*q i) atTop atTop :=
    tendsto_atTop_mono' atTop (show ∀ᶠ i in atTop, q i ≤ 2*q i from by
      filter_upwards [hq.eventually (eventually_gt_atTop (0:ℝ))] with i hi
      linarith) hq
  exact (single _ _ _ hq ha).sub ((single _ _ _ h2 hb).div_const 2)

variable {Ω : Type} [MeasurableSpace Ω]
theorem continuum (μ : Measure Ω) (t : Ω → ℝ) (q f g : ℕ → ℝ)
    (ht : ∀ x, 0≤t x) (hi : Integrable (fun x => (t x)^2) μ)
    (hq : Tendsto q atTop atTop) (pq : ∀ i, 0<q i)
    (pf : ∀ i, 0≤f i ∧ f i ≤ 1) (pg : ∀ i, 0≤g i ∧ g i ≤ 1)
    (a b : ℝ) (ha : Tendsto f atTop (𝓝 a)) (hb : Tendsto g atTop (𝓝 b))
    (meas : ∀ i, AEStronglyMeasurable (fun x => test (t x) (q i) (f i) (g i)) μ) :
    Tendsto (fun i => ∫ x, test (t x) (q i) (f i) (g i) ∂μ)
      atTop (𝓝 (∫ x, ((t x)^2*a-(t x)^2*b/2) ∂μ)) := by
  refine tendsto_integral_of_dominated_convergence (fun x => (t x)^2) meas hi ?_ ?_
  · intro i
    filter_upwards with x
    have h := deficit _ _ _ (ht x) (pq i) (pf i).1
    have e := deficit _ _ _ (ht x) (show 0<2*q i by have := pq i; positivity) (pg i).1
    unfold test
    rw [Real.norm_eq_abs, abs_le]
    constructor <;> nlinarith [mul_le_of_le_one_right (sq_nonneg (t x)) (pf i).2,
       mul_le_of_le_one_right (sq_nonneg (t x)) (pg i).2]
  filter_upwards with x
  exact high _ (ht x) q f g hq a b ha hb

-- An invariant event under a mixing transformation is trivial.
theorem zeroOne (p : ℝ) (x : ℕ → ℝ) (same : ∀ i, x i=p)
    (mix : Tendsto x atTop (𝓝 (p*p))) : p=0 ∨ p=1 := by
  have hp : Tendsto x atTop (𝓝 p) := tendsto_const_nhds.congr' (Eventually.of_forall
    (fun i => (same i).symm))
  have he := tendsto_nhds_unique hp mix
  have h : p*(p-1)=0 := by nlinarith
  simpa [sub_eq_zero] using mul_eq_zero.mp h
#print axioms continuum
#print axioms zeroOne

theorem loss (μ : Measure Ω) [IsProbabilityMeasure μ] (z : Ω → ℝ)
    (h : Integrable z μ) (h2 : Integrable (fun x => (z x)^2) μ) :
    1 - (2*(∫ x, z x ∂μ) - ∫ x, (z x)^2 ∂μ) =
      ∫ x, (1-z x)^2 ∂μ := by
  have he : (fun x => (1-z x)^2) = fun x => (1:ℝ) - 2*z x + (z x)^2 := by
    funext x
    ring
  have hi : Integrable (fun x => (1:ℝ)-2*z x) μ := (integrable_const (1:ℝ)).sub (h.const_mul 2)
  rw [he,integral_add hi h2, integral_sub (integrable_const (1:ℝ)) (h.const_mul 2),integral_const_mul]
  simp
  ring

theorem gap (μ : Measure Ω) (z : Ω → ℝ)
    (h : Integrable (fun x => (1-z x)^2) μ)
    (hz : ¬ z =ᵐ[μ] fun _ => 1) :
    0 < ∫ x, (1-z x)^2 ∂μ := by
  refine lt_of_le_of_ne (integral_nonneg (fun x => sq_nonneg _)) ?_
  intro e
  apply hz
  filter_upwards [(integral_eq_zero_iff_of_nonneg (fun x => sq_nonneg (1-z x)) h).mp e.symm] with x hx
  exact (sub_eq_zero.mp (sq_eq_zero_iff.mp hx)).symm
#print axioms loss
#print axioms gap
end Local
