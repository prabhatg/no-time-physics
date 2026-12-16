import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
open Real Filter Topology
namespace Envelope

-- x=h√Q. R is Q*(M2-Q*J). K absorbs the damping anchor and h^-4.
theorem obstruction (R : ℝ → ℝ) (K M : ℝ) (hM : 0 < M)
    (target : Tendsto R atTop (𝓝 M))
    (cap : ∀ᶠ x in atTop, R x ≤ K * (x^4 * exp (-x))) : False := by
  have z := (tendsto_pow_mul_exp_neg_atTop_nhds_zero 4).const_mul K
  have h := le_of_tendsto_of_tendsto target z cap
  simpa using (not_lt_of_ge (show M ≤ 0 by simpa using h)) hM

theorem envelope (A D J z : ℝ)
    (close : D/2 ≤ J) (cap : J ≤ A * exp (-z)) :
    D/2 * exp z ≤ A := by
  have h := mul_le_mul_of_nonneg_right (close.trans cap) (exp_pos z).le
  rwa [mul_assoc, ← exp_add, neg_add_cancel, exp_zero, mul_one] at h

#print axioms obstruction
#print axioms envelope
end Envelope
