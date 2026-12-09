-- A source token is deposited in exactly one sink at each local exchange.
theorem depositEnergy (fuel work heat : Nat) :
    fuel + (work + 1) + heat = (fuel + 1) + work + heat := by omega
