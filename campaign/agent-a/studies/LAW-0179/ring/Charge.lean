import Std
namespace Charge
-- A hopping term preserves total charge, but cannot conserve it at both ends.
theorem transfer (a b j : Int) : (a-j)+(b+j)=a+b := by omega
theorem projected (a b j : Int) (nonzero : j ≠ 0) :
    ¬ (a-j=a ∧ b+j=b) := by omega
theorem compensate (a b j k : Int) :
    (a-j+k=a ∧ b+j-k=b) ↔ j=k := by omega
theorem occupancy (n v : Int) (domain : -1 ≤ n ∧ n ≤ 1) (ans : 2*n = -v) :
    -2 ≤ v ∧ v ≤ 2 := by omega
-- Integer coefficients after decomposing the face, no integral frequency assumption.
theorem subtraction (g x : Int) : (g-x)-g= -x := by omega
theorem cancelled (g x : Int) : (g-x)-g+x=0 := by omega
theorem fourCharges (k : Int) : k+k+k+k=(2*2)*k := by omega
theorem gap (u s j : Int) (p : s*s=u*u+4*j*j) :
    (s-u)*(s+u)=4*j*j := by
  simp only [Int.mul_add, Int.sub_mul, Int.mul_comm u s]
  omega
theorem noCanonical (d : Nat) (pos : 0<d) (a b : Int) (cyclic : a=b) :
    a-b ≠ (d:Int) := by omega
#print axioms transfer
#print axioms projected
#print axioms compensate
#print axioms occupancy
#print axioms subtraction
#print axioms cancelled
#print axioms fourCharges
#print axioms gap
#print axioms noCanonical
end Charge
