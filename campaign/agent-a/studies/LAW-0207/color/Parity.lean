import Std
namespace Parity
theorem fixed (n : Nat) (p : Nat) (h : p < 2) :
    ((n%2=p ∧ (n+2)%2=p ∧ (n+1)%2≠p) ∨
     (n%2≠p ∧ (n+2)%2≠p ∧ (n+1)%2=p)) := by omega
theorem cancellation (extra : Int) (h : 189 - 27 + extra = 0) :
    extra= -162 := by omega
theorem center (h i j t : Int) :
    ((h+t)+(i+t)+(j+t))%3 = (h+i+j)%3 := by omega
theorem correction (u v : Nat) :
    (u+v)*(u+v) = u*(u+2*v)+v*v := by
  rw [Nat.two_mul]
  simp [Nat.add_mul,Nat.mul_add,Nat.mul_comm, Nat.mul_left_comm]
  omega
theorem triplet (k : Nat) (h : 6 ≤ k) :
    (k-3)+(k-3)=k+(k-6) := by omega
#print axioms fixed
#print axioms cancellation
#print axioms center
#print axioms correction
#print axioms triplet
end Parity
