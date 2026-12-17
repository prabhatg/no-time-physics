import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open MeasureTheory Real
namespace Probe
noncomputable section

theorem fringe : (∫ u in (-π)..π, Real.cos u) / (2 * π) = 0 := by
  rw [integral_cos, sin_neg, sin_pi]
  simp

-- Residuals refer to the two mixed terms together and the smooth-smooth term.
theorem contrast (a b c d : ℝ)
    (ha : |a| ≤ 1/4) (hb : |b| ≤ 1/192)
    (hc : |c| ≤ 1/4) (hd : |d| ≤ 1/192) :
    143/192 ≤ 1 + c + d ∧ |(a+b)/(1+c+d)| ≤ 49/143 := by
  have hpos : 143/192 ≤ 1 + c + d := by
    linarith [(abs_le.mp hc).1, (abs_le.mp hd).1]
  refine ⟨hpos, ?_⟩
  have hp : 0 < 1 + c + d := by linarith
  rw [abs_div, abs_of_pos hp, div_le_iff₀ hp]
  linarith [abs_add_le a b]

-- Timelike lengths on the early central ball, with the endpoint smeared.
theorem early (t u a b : ℝ) (ht : 1/4 ≤ t) (ht' : t ≤ 1/3)
    (hu : 15/16 ≤ u) (hu' : u ≤ 17/16)
    (ha : a ≤ 1/64) (ha' : 0 ≤ a) (hb : b ≤ 9/256) (hb' : 0 ≤ b) :
    0 < t^2-a ∧ t^2-a < (u-t)^2-b ∧ (u-t)^2-b ≤ 1 := by
  have h : (29/48:ℝ) ≤ u-t := by linarith
  have k : u-t ≤ (13/16:ℝ) := by linarith
  refine ⟨?_, ?_, ?_⟩
  · nlinarith
  · nlinarith [mul_self_le_mul_self (by norm_num) h, mul_self_le_mul_self (by linarith) ht']
  · nlinarith [mul_self_le_mul_self (by linarith) k]

-- Invariant integer ratios on one common lattice with arbitrary spacing.
theorem ratio (r : ℝ) (m n : ℤ) (hr : 0 < r) :
    r^2 * m / (r^2 * n) = ((m / (n:ℚ) : ℚ) : ℝ) := by
  push_cast
  rw [mul_div_mul_left _ _ (ne_of_gt (pow_pos hr 2))]

variable {Ω : Type*} [MeasurableSpace Ω]
open scoped Classical
def outside (q : ℝ) : ℝ := if ∀ r : ℚ, q ≠ (r : ℝ) then 1 else 0

theorem impossible (μ : Measure Ω) (q g : Ω → ℝ)
    (noatom : ∀ r : ℚ, ∀ᵐ x ∂μ, q x ≠ (r : ℝ))
    (positive : 0 < ∫ x, g x ∂μ)
    {Λ : Type*} [MeasurableSpace Λ] (ν : Measure Λ) (p w : Λ → ℝ)
    (lattice : ∀ᵐ y ∂ν, ∃ r : ℚ, p y = (r : ℝ)) :
    (∫ y, w y * outside (p y) ∂ν) < ∫ x, g x * outside (q x) ∂μ := by
  have left : (fun y => w y * outside (p y)) =ᵐ[ν] fun _ => (0:ℝ) := by
    filter_upwards [lattice] with y hy
    rcases hy with ⟨r, hr⟩
    have neg : ¬ ∀ s : ℚ, p y ≠ (s : ℝ) := fun he => he r hr
    simp [outside, neg]
  have right : (fun x => g x * outside (q x)) =ᵐ[μ] g := by
    filter_upwards [ae_all_iff.mpr noatom] with x hx
    simp [outside, hx]
  rw [integral_congr_ae left, integral_congr_ae right]
  simpa using positive
#print axioms fringe
#print axioms contrast
#print axioms early
#print axioms ratio
#print axioms impossible
end
end Probe
