import Std

namespace ClockRecord

/-- Any deterministic endpoint observer predicts the same value after a
    permutation that preserves both measured standard records. -/
theorem same_two_records {A B R : Type} (f : A → B → R)
    (a a' : A) (b b' : B) (ha : a=a') (hb : b=b') :
    f a b = f a' b' := by
  rw [ha,hb]

/-- For signed measurements recorded in integer bins, a split larger than
    twice the allowance rules out a common estimate at the given accuracy. -/
theorem common_estimate_fails (a b p eps : Int) (h : 2*eps < b-a) :
    ¬ (p-a ≤ eps ∧ b-p ≤ eps) := by omega

end ClockRecord
