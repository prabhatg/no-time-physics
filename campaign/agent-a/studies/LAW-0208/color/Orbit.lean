import Std
namespace Orbit

theorem centers (n : Int) : (n+3)%3=n%3 := by omega
theorem parityCopies (n : Nat) : (n%2 = (n+2)%2) ∧ (n%2 ≠ (n+1)%2) := by omega
theorem weight (a b : Nat) : (a+3)+(b+3)=(a+b)+6 := by omega
theorem required (r : Int) (h : 56*(-3)+r=0) : r=168 := by omega
theorem conditionalCharge (n : Int) :
    (2*(n+3) - 2*n)%3=0 := by omega
theorem star (k : Nat) (h : k≥6) : (k-1)+4=k+3 := by omega
#print axioms centers
#print axioms parityCopies
#print axioms weight
#print axioms required
#print axioms conditionalCharge
#print axioms star
end Orbit
