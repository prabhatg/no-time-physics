import Std
namespace Test
-- Detailed balance unaffected by multiplying both directional rates by any common factor.
theorem common (p n f : Nat) : (f*p)*n = p*(f*n) := by ac_rfl
-- Radius and gap scale oppositely. Numerators and denominators in common units.
theorem invariant (a b r e : Nat) :
  (r*a)*(e*b)=(r*e)*(a*b) := by ac_rfl
-- Any function of the common local exponent inherits the identification problem.
theorem ambiguous {Y : Type} (read : Nat → Y) (a b r e : Nat) :
    read ((r*a)*(e*b)) = read ((r*e)*(a*b)) := by rw [invariant]
#print axioms common
#print axioms invariant
#print axioms ambiguous
end Test
