import Std
namespace Null
-- Finite signed linear functional clearing common denominators.
theorem compensate (a v z w d : Int) (h : v+z=0) :
    a + d*v + d*z + w = a+w := by
  have e : z = -v := by omega
  rw [e,Int.mul_neg]
  omega
theorem distinguish (x y e : Int) (h : x=y+e) (j : e>0) : y<x := by omega
theorem negativeBare (n : Int) (h : 0<n) : 16*n-17*n<0 := by omega
#print axioms compensate
#print axioms distinguish
#print axioms negativeBare
end Null
