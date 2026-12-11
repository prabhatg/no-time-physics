import Lean

-- Exact scaled units. The real-valued companion is in force-clock.smt2.
theorem sharedShiftInvisible (time bias shift : Int) :
    (time + shift) + (bias - shift) = time + bias := by omega

theorem arbitraryReadersShiftInvisible {Clock : Type} (time shift : Int)
    (bias : Clock → Int) (reader : Clock) :
    (time + shift) + (bias reader - shift) = time + bias reader := by omega

theorem independentAnchorFixesInterval (time other bias reading : Int)
    (first : reading = time + bias) (second : reading = other + bias) :
    time = other := by omega

theorem oppositeHistoriesBreakScalarCall (base odd call tolerance : Int)
    (separated : odd > tolerance)
    (plusLow : base + odd - tolerance ≤ call)
    (minusHigh : call ≤ base - odd + tolerance) : False := by omega

theorem anchorErrorBound (time estimate bias biasEstimate reading tolerance : Int)
    (measured : reading = time + bias) (recovered : estimate = reading - biasEstimate)
    (lower : -tolerance ≤ bias - biasEstimate)
    (upper : bias - biasEstimate ≤ tolerance) :
    -tolerance ≤ estimate - time ∧ estimate - time ≤ tolerance := by omega
