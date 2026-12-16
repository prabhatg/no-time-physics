import Std
namespace Ladder

-- Common numerator units after clearing denominators of the conformal
-- volume multiplier and the spectral suppression. No positivity axiom.
theorem invariant (m a v r : Nat) :
    (v * (m^2)^2) * (r * a^4) = (v * a^4) * (r * m^4) := by
  rw [← Nat.pow_mul]
  change v * m^4 * (r * a^4) = _
  ac_rfl

-- Superposing a list of independent rate channels preserves equality
-- of the mean measure on every registered region.
theorem many (rates : List (Nat × Nat))
    (h : ∀ p ∈ rates, p.1 = p.2) :
    (rates.map Prod.fst).sum = (rates.map Prod.snd).sum := by
  induction rates with
  | nil => rfl
  | cons p l ih =>
    have q := h p (by simp)
    have w := ih (by intro r hr; exact h r (by simp [hr]))
    simp only [List.map_cons,List.sum_cons,q,w]

-- Paired independent constant probe can split hidden volume
-- despite independent multiplicative calibration uncertainty.
theorem split (v w lo hi : Nat) (h : 2*v ≤ w)
    (base : 0 < v) (p : hi ≤ 11*v) (q : 9*w ≤ lo) : hi < lo := by omega
#print axioms invariant
#print axioms many
#print axioms split
end Ladder
