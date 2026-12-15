import Std
namespace Sector

theorem pure (a b k : Int) : a+k+(b-k)=a+b := by omega

theorem source (a b q : Int) (h : a-b=q) : a+1-b=q+1 := by omega

theorem sink (a b q : Int) (h : a-b=q) : a-(b+1)=q-1 := by omega

theorem winding (p r : Int) (h : r ≠ 0) :
    (p+1)*r - p*r ≠ 0 := by
  rw [Int.add_mul, Int.one_mul]
  omega

theorem noRestore (p r : Int) (h : r ≠ 0) :
    (p+1)*r + (-p)*r ≠ 0 := by
  rw [Int.add_mul, Int.one_mul, Int.neg_mul]
  omega

theorem plateau (f r y : Int) (a : r ≤ f) (b : -r ≤ y) :
    (if f+y < 0 then -(f+y) else f+y) - f = y := by
  rw [if_neg (by omega)]
  omega

#print axioms pure
#print axioms winding
#print axioms plateau
end Sector
