import Std
namespace Reader
theorem parentPhase (p q L : Int) : p*L + (q-p)*L = q*L := by
  rw [Int.sub_mul]; omega
theorem missing (p L : Int) : p*L + (-p)*L = 0 := by
  rw [Int.neg_mul]; omega
theorem offset (p L r : Int) : p*(L-r)+p*r = p*L := by
  rw [Int.mul_sub]; omega
theorem signed (L r : Int) (g : L > 0) (a : 10*r ≥ 9*L) : 20*r > 11*L := by omega
theorem reserve (a n m : Nat) (h : a ≤ n) :
    a * m + (n-a) * m = n*m := by rw [← Nat.add_mul, Nat.add_sub_of_le h]
#print axioms parentPhase
#print axioms missing
#print axioms offset
#print axioms signed
#print axioms reserve
end Reader
