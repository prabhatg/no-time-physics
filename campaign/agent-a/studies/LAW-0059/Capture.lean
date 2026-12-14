import Lean

-- Each receiver observes its own Bernoulli thinning of the same marks.
-- Products are the numerator identities for the unregularized estimator.
theorem independentReceiptMoments (n p q : Nat) :
    (n * p) * (n * q) = n * (n * p * q) := by
  simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem joinedMomentsIdentifyCount (n m overlap : Nat) (h : 0 < overlap)
    (equalProducts : n * overlap = m * overlap) : n = m :=
  Nat.eq_of_mul_eq_mul_right h equalProducts

theorem allObservationsEqual {Observation Answer : Type} (est : Observation → Answer)
    (small large : Observation) (h : small = large) :
    est small = est large := congrArg est h

theorem crossedClocksAndSeparatedBands :
    (40_000 : Nat) * 104 = 41_600 * 100 ∧ 40_000 * 101 < 41_600 * 99 := by decide

theorem additiveRouteCollision :
    (41_600 : Nat) + 41_600 = 25_600 + 57_600 ∧
    (41_600 : Nat) * 41_600 ≠ 25_600 * 57_600 := by decide
