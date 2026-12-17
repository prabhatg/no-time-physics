import Std
namespace Cross
theorem finite (a b s d k : Int) (ha : a=d+k) (hb : b=d+k+s) : b-a=s := by omega
theorem ratio (a b s t : Nat) (h : a*b=s*t) (z : Nat) :
 (z*a)*b=(z*s)*t := by rw [Nat.mul_assoc,Nat.mul_assoc,h]
theorem unknown (a b k : Int) (h : k ≠ 0) (ha : a=b+k) : a≠b := by omega
theorem lower (a b k : Int) (h : a>0) (hk : k≥0) :
 a*(b+k)≥a*b := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
#print axioms finite
#print axioms ratio
#print axioms unknown
#print axioms lower
end Cross
