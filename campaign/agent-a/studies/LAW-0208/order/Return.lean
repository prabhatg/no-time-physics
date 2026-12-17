import Std
namespace ReturnTest
-- Absolute phase offset leaves every momentum indistinguishable.
theorem shift (p x a : Int) : p*(x-a)+p*a=p*x := by
  rw [Int.mul_sub]; omega
-- Cancellation of common energy offsets.
theorem energy (u v c t : Int) : (u+c)*t-(v+c)*t=(u-v)*t := by
  rw [Int.add_mul,Int.add_mul,Int.sub_mul]; omega
theorem costs (n k low high : Nat) (h : k ≤ n) (b : low ≤ high) :
    k*low + (n-k)*low ≤ n*high := by
  rw [← Nat.add_mul,Nat.add_sub_of_le h]
  exact Nat.mul_le_mul_left _ b
#print axioms shift
#print axioms energy
#print axioms costs
end ReturnTest
