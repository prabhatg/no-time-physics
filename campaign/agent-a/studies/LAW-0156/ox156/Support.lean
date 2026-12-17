import Std
namespace Ox156
-- With no incoming edge to a cut, total initial charge on that side must be nonnegative.
theorem cut (start inward outward : Int) (i : inward=0) (o : 0 ≤ outward)
    (balance : start + inward - outward = 0) : 0 ≤ start := by omega
theorem frozen (start inward outward edge : Int) (i : inward=0)
    (empty : start=0) (balance : start + inward - outward = 0)
    (h : 0 ≤ edge) (bound : edge ≤ outward) : edge=0 := by omega
-- On row 1788, S14, S24 and S54 all take charge out of slot four.
theorem noProton (a b c : Nat) (balance : (0:Int)-a-b-c=1) : False := by omega
theorem missingUp (a b c : Nat) (balance : (-1:Int)-a-b-c=0) : False := by omega
theorem down (a b c : Nat) (balance : (1:Int)-a-b-c=1) :
    a=0 ∧ b=0 ∧ c=0 := by omega
#print axioms cut
#print axioms frozen
#print axioms noProton
#print axioms missingUp
#print axioms down
end Ox156
