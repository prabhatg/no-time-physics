import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith

open MeasureTheory
namespace Delay

-- Passive per-arrival delay kernel. Rotation can include attenuation.
theorem passive (μ : Measure ℝ) [IsProbabilityMeasure μ] (g : ℝ → ℂ)
    (hg : ∀ᵐ t ∂μ, ‖g t‖ ≤ 1) (z : ℂ) :
    ‖z * (∫ t, g t ∂μ)‖ ≤ ‖z‖ := by
  have hb : ‖∫ t, g t ∂μ‖ ≤ 1 := by
    simpa using norm_integral_le_of_norm_le_const hg
  rw [norm_mul]
  exact mul_le_of_le_one_right (norm_nonneg z) hb

-- Any new, independently timed normalized release needs a minimum share.
theorem share (slow fast incoming : ℂ) (A C I e : ℝ)
    (hs : ‖slow‖ ≤ A) (hf : ‖fast‖ ≤ C) (hi : ‖incoming‖ ≤ I)
    (h0 : 0 ≤ e) (h1 : e ≤ 1)
    (hit : 1 ≤ ‖(1-e) • slow + e • fast + incoming‖) :
    1 - I - A ≤ e*(C-A) := by
  have b := (norm_add_le ((1-e) • slow + e • fast) incoming)
  have a := norm_add_le ((1-e) • slow) (e • fast)
  rw [norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs,
      abs_of_nonneg (sub_nonneg.mpr h1), abs_of_nonneg h0] at a
  linarith [mul_le_mul_of_nonneg_left hs (sub_nonneg.mpr h1),
    mul_le_mul_of_nonneg_left hf h0]

-- A dominant second pulse within the triangle envelope is insensitive to phase.
theorem phase (fast slow : ℂ) :
    |‖fast + slow‖ - ‖fast‖| ≤ ‖slow‖ := by
  simpa using abs_norm_sub_norm_le (fast + slow) fast

#print axioms passive
#print axioms share
#print axioms phase
end Delay
