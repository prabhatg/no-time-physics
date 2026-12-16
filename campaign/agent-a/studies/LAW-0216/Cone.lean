import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
open MeasureTheory Filter Topology
namespace Cone
variable {Ω : Type*} [MeasurableSpace Ω]

-- On the space of squared radii with a positive control measure, the
-- signed radial multiplier is included in F. Damping at one frequency
-- provides the integrable envelope. The convergence is at real infinity.
theorem extract (μ : Measure Ω) (s w b : Ω → ℝ) (F : ℝ → Ω → ℝ)
    (hb : Integrable b μ) (hs : ∀ x, 0 ≤ s x)
    (hm : ∀ᶠ q in atTop, AEStronglyMeasurable (F q) μ)
    (cap : ∀ᶠ q in atTop, ∀ᵐ x ∂μ, ‖F q x‖ ≤ b x)
    (null : ∀ x, s x = 0 → ∀ q, F q x = w x)
    (inside : ∀ x, 0 < s x → Tendsto (fun q => F q x) atTop (𝓝 0)) :
    Tendsto (fun q => ∫ x, F q x ∂μ) atTop
      (𝓝 (∫ x, if s x = 0 then w x else 0 ∂μ)) := by
  refine tendsto_integral_filter_of_dominated_convergence b hm cap hb ?_
  filter_upwards with x
  by_cases h : s x = 0
  · simp only [if_pos h, null x h]
    exact tendsto_const_nhds
  · simp only [if_neg h]
    exact inside x (lt_of_le_of_ne (hs x) (Ne.symm h))

theorem detector (J : ℝ → ℝ) (c : ℝ)
    (h : Tendsto (fun q => q*J q) atTop (𝓝 c)) :
    Tendsto (fun q => q*(J q-J (2*q))) atTop (𝓝 (c/2)) := by
  have h2 : Tendsto (fun q : ℝ => 2*q) atTop atTop :=
    tendsto_atTop_mono' atTop (show ∀ᶠ q : ℝ in atTop, q ≤ 2*q from by
      filter_upwards [eventually_gt_atTop (0:ℝ)] with q hq
      linarith) tendsto_id
  have e := h.sub ((h.comp h2).div_const 2)
  rw [show c - c/2=c/2 by ring] at e
  refine e.congr' ?_
  filter_upwards with q
  dsimp
  ring

-- An exact cone contribution on a random strict row requires
-- a nonempty supported pair, even for globally prepared signed marks.
theorem absent (μ : Measure Ω) (A : Set Ω) (W : Ω → ℝ)
    (zero : μ A = 0) (support : ∀ x, x ∉ A → W x=0) :
    (∫ x, W x ∂μ) = 0 := by
  have h : ∀ᵐ x ∂μ, x ∉ A := by
    rw [ae_iff]
    simpa using zero
  rw [show (0:ℝ) = ∫ _x : Ω, (0:ℝ) ∂μ by simp]
  exact integral_congr_ae (h.mono support)
#print axioms extract
#print axioms detector
#print axioms absent
end Cone
