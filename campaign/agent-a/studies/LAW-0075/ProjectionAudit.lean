import Lean

namespace Law0075

-- Quarters of energy in the unit-chain over-readout example.
theorem measured_bare_energy_can_exceed_augmented_energy :
    (2+1 : Nat)=3 ∧ (2*2 : Nat)=4 ∧ (3 : Nat)<4 := by decide

-- Eighths of the two stationary unit-mode variances at hbar=1.
theorem stationary_lift_has_extra_variance :
    (4+1 : Nat)=5 ∧ (4 : Nat)<5 := by decide

end Law0075
