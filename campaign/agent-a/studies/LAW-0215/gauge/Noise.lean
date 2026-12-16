import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Noise
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
-- Real and imaginary parts can be viewed in a realified Hilbert space.
-- u and v are the two contractions, including the phase sign.
theorem pair (a b c d : E) (ha : ‖a‖ = ‖c‖) (hb : ‖b‖ = ‖d‖)
    (k : ℝ) (hk : k = ⟪a,b⟫-⟪c,d⟫) (hq : k^2 = 2) :
    1 ≤ 2 * ‖a‖^2 * ‖b‖^2 := by
  have h : |k| ≤ 2 * ‖a‖ * ‖b‖ := by
    rw [hk]
    have h1 := abs_real_inner_le_norm a b
    have h2 := abs_real_inner_le_norm c d
    rw [← ha, ← hb] at h2
    linarith [abs_sub (⟪a,b⟫) (⟪c,d⟫)]
  have h3 := pow_le_pow_left₀ (abs_nonneg k) h 2
  rw [sq_abs] at h3
  nlinarith

-- Source, bright, dark, output variances scaled by sqrt(5).
theorem bound (x r b y : ℝ) (source : 2*x = 3)
    (arms : r+b = 2) (h : 5 ≤ 2*x*r) (g : 5 ≤ 2*b*y)
    (hy : 0 ≤ y) : 15 ≤ 2*y := by
  have hu : 3*b ≤ 1 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hu hy]

theorem impossible (b y : ℝ) (dark : b = 0) (g : 5 ≤ 2*b*y) : False := by
  rw [dark] at g; norm_num at g
#print axioms pair
#print axioms bound
#print axioms impossible
end Noise
