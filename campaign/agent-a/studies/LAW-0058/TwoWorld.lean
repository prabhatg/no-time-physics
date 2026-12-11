import Lean

theorem identicalRecordForcesIdenticalCall {Record Call : Type}
    (predict : Record → Call) (a b : Record) (same : a = b) :
    predict a = predict b := congrArg predict same

theorem separatedIntervalsCannotSharePrediction
    (low high tolerance prediction : Int) (separated : low + 2 * tolerance < high)
    (lowBound : prediction ≤ low + tolerance)
    (highBound : high - tolerance ≤ prediction) : False := by omega

theorem distinctPooledVolumes :
    (7 : Nat)^2 + 1^2 = 5^2 + 5^2 ∧ (7 : Nat) + 1 ≠ 5 + 5 := by decide

-- Cross-multiplied exact rational examples in the units of each denominator.
theorem densityScaleCollision :
    (6 : Nat)^2 * 25 = 5^2 * 36 ∧ (6 : Nat) ≠ 5 := by decide

theorem equalDiamondVolumeDifferentCentralMetric :
    (20 : Int) * 6 + 3 * (6 - 6) = 20 * 6 ∧ (20 : Int) + 3 ≠ 20 := by decide
