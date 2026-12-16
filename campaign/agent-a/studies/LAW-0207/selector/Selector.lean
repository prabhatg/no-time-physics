import Std
namespace Selector
-- A calibrated common line with score a*u=b*v drops from the sign test.
theorem side (a b u v h k : Nat) (e : a*u=b*v) :
    (a*u+h > b*v+k) ↔ (h>k) := by omega
theorem threshold (a b u v : Nat) :
    a*(u+v) > u*(a+b) ↔ a*v > u*b := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm a u]
  omega
-- Equal treatment of the three pairs cannot give exactly two selected faces.
theorem triangle (a b c : Nat) (x : a=b) (y : b=c) : a+b+c ≠ 2 := by omega
theorem hidden (x y z : Nat) : 3*(x+y+z) = (x+y+z)+(y+z+x)+(z+x+y) := by omega
#print axioms side
#print axioms threshold
#print axioms triangle
#print axioms hidden
end Selector
