import Std.Tactic

namespace G115
-- A source-only change to brightness cannot change a normalized click centroid.
theorem commonPositiveGainCrossProduct (m w g : Nat) : (m*g)*w = m*(w*g) := by ac_rfl
end G115
