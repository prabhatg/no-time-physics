import Std.Tactic

namespace G113
theorem composedPulseGaps (k m n : Nat) : k^(m+n) = k^m * k^n := Nat.pow_add k m n
theorem threeRatio : (5:Nat)^3=125 ∧ (4:Nat)^3=64 := by decide
end G113
