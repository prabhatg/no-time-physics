import Std
namespace Ground
theorem bound (b b₀ c k : Nat) (pos : k>0)
    (h : (k-c)*b ≤ k*b₀) (small : 101*c < k) :
    100*b ≤ 101*b₀ := by
  have s : c ≤ k := by omega
  have j := Nat.mul_le_mul_right b (Nat.le_of_lt small)
  rw [Nat.sub_mul] at h
  have r : k*(100*b) ≤ k*(101*b₀) := by
    rw [←Nat.mul_assoc, Nat.mul_comm k 100, Nat.mul_assoc, ←Nat.mul_assoc k 101, Nat.mul_comm k 101, Nat.mul_assoc]
    rw [Nat.mul_assoc] at j
    omega
  exact Nat.le_of_mul_le_mul_left r pos
theorem residueBudget (n m p d : Nat) (h : n*m=p+d) : n*m-d=p := by omega
#print axioms bound
#print axioms residueBudget
end Ground
