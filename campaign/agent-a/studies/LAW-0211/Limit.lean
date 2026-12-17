import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Physical

theorem moment {ι : Type} [MeasurableSpace ι] (μ : Measure ι)
    (t a : ι → ℝ) (pt : ∀ i, 0<t i) (pa : ∀ i, 0≤a i)
    (hi : Integrable a μ)
    (hm : ∀ n : ℕ, AEStronglyMeasurable (fun i => a i * (1-t i/(n+t i))) μ) :
    Tendsto (fun n : ℕ => ∫ i, a i * (1-t i/(n+t i)) ∂μ) atTop (𝓝 (∫ i, a i ∂μ)) := by
  apply tendsto_integral_of_dominated_convergence a hm hi
  · intro n
    filter_upwards with i
    have ht := pt i
    have ha := pa i
    have h : t i/(n+t i) ≤ 1 := by rw [div_le_iff₀ (by positivity)]; simp
    rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg ha (sub_nonneg.mpr h))]
    exact mul_le_of_le_one_right ha (sub_le_self _ (by positivity))
  · filter_upwards with i
    have h : Tendsto (fun n : ℕ => t i / (n + t i)) atTop (𝓝 0) := by
      apply tendsto_const_nhds.div_atTop
      apply tendsto_atTop_mono _ (tendsto_natCast_atTop_atTop (R := ℝ))
      intro n
      exact le_add_of_nonneg_right (pt i).le
    simpa using ((tendsto_const_nhds (x := a i)).mul ((tendsto_const_nhds (x := (1:ℝ))).sub h))

theorem projected (a b : ℕ → ℝ) (m s : ℝ) (hs : 0<s)
    (ha : Tendsto a atTop (𝓝 m)) (hb : Tendsto b atTop (𝓝 s)) :
    Tendsto (fun n => m*a n/b n) atTop (𝓝 (1/(s/m^2))) := by
  rw [show 1/(s/m^2)=m*m/s by field_simp; ring]
  exact ((tendsto_const_nhds (x := m)).mul ha).div hb hs.ne'

theorem noRateEstimator {α β : Type} (pin : α → β) (f : β → ℝ) (rate : α → ℝ)
    (b : α) (r : ℕ → α) (hp : ∀ᶠ n in atTop, pin (r n) = pin b)
    (hg : Tendsto (fun n => rate (r n)) atTop atTop) :
    ∃ a, pin a = pin b ∧ f (pin a) < rate a := by
  obtain ⟨n,hp',hg'⟩ := (hp.and (hg.eventually (eventually_gt_atTop (f (pin b))))).exists
  refine ⟨r n,hp',?_⟩
  rwa [hp']
#print axioms moment
#print axioms projected
#print axioms noRateEstimator
end Physical
