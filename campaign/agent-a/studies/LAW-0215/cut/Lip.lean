import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Lip
noncomputable section
def den (m u v : ℝ) := (1+m*u)^2 + (m*v)^2

theorem positive (m u v : ℝ) (hv : 0 < v) : 0 < den m u v := by
  by_cases h : m=0
  · simp [den,h]
  exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero (mul_ne_zero h hv.ne'))

-- L = u+iv, upper lip q=−s. y is the imaginary part of X after inversion.
theorem invert (s m u v : ℝ) (hs : 0 < s) (hv : 0 < v) :
    let x := -m*(1+m*u)/(s*den m u v)
    let y := m^2*v/(s*den m u v)
    (x*(1+m*u) - y*(m*v)) * s = -m ∧ x*(m*v)+y*(1+m*u)=0 := by
  dsimp
  have hp := positive m u v hv
  constructor <;> field_simp <;> unfold den <;> ring

theorem measured (μ : Measure ℝ) (s u v : ℝ) (hs : 0 < s) (hv : 0 < v)
    (hi : Integrable (fun m => m^2*v/(s*den m u v)) μ)
    (matter : ¬ ∀ᵐ m ∂μ, m=0) :
    0 < ∫ m, m^2*v/(s*den m u v) ∂μ := by
  have hp : ∀ᵐ m ∂μ, 0 ≤ m^2*v/(s*den m u v) := by
    filter_upwards with m
    have hd := positive m u v hv
    positivity
  refine lt_of_le_of_ne (integral_nonneg_of_ae hp) ?_
  intro e
  have hzero := (integral_eq_zero_iff_of_nonneg_ae hp hi).mp e.symm
  apply matter
  filter_upwards [hzero] with m hm
  by_contra hn
  have hd := positive m u v hv
  have ht : 0 < m^2*v/(s*den m u v) := by positivity
  exact ht.ne' hm

#print axioms positive
#print axioms invert
#print axioms measured
end
end Lip
