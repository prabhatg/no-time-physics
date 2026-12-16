import Std
namespace Cone
-- Cleared first derivatives, d = T0−E0 and s = gap ratio slope.
theorem split (d s w v : Int) (rate : d*s = w-v) :
    d*s+v=w := by omega
theorem alone (d s w v : Int) (rate : d*s = w-v) :
    d*s=w ↔ v=0 := by omega
theorem smallGap (x y a b : Int) (hx : 0<x) (h : x<y)
    (he : x*a=y*b) (hb : 0<b) : b<a := by
  have k := Int.mul_lt_mul_of_pos_right h hb
  apply Classical.byContradiction
  intro g
  have z := Int.mul_le_mul_of_nonneg_left (Int.le_of_not_gt g) (Int.le_of_lt hx)
  omega
theorem threshold (p e : Int) :
    (2*e)*(2*e)-(2*p)*(2*p)=4*(e*e-p*p) := by
  have twice (x : Int) : 2*x = x+x := by omega
  simp only [twice,Int.add_mul,Int.mul_add]
  omega
#print axioms split
#print axioms alone
#print axioms smallGap
#print axioms threshold
end Cone
