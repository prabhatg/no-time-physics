import Std
namespace Mirror
theorem bound (e x y : Int) (h : y=e*x) : y*y=e*e*(x*x) := by
  rw [h, Int.mul_assoc, ← Int.mul_assoc x e x, Int.mul_comm x e, Int.mul_assoc e x x, Int.mul_assoc]
theorem cancel (u v a b l : Int) (h : a=l*u+v) (k : b=l*u) :
    a-b=v := by omega
theorem paths (flow cut price : Nat) (a : flow ≤ price) (b : price ≤ cut)
    (c : flow=cut) : price=flow := by omega
theorem center (q : Int) : (q-q)%3=0 := by omega
#print axioms bound
#print axioms cancel
#print axioms paths
#print axioms center
end Mirror
