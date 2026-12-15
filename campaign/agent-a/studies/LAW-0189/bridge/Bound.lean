import Std
namespace Slab
theorem contraction (m s k d h : Nat)
    (operator : m ≤ 1) (input : s ≤ k*d*d)
    (output : 4*h*h ≤ m*s) : 4*h*h ≤ k*d*d := by
  have w := Nat.mul_le_mul_right s operator
  omega

theorem witness (m s k d h a : Nat)
    (input : s ≤ k*d*d) (output : 4*h*h ≤ m*s)
    (separate : a*(k*d*d) < 4*h*h) : a < m := by
  apply Nat.lt_of_not_ge
  intro r
  have v : m ≤ a := by omega
  have w := Nat.mul_le_mul v input
  omega

theorem slab (s k d h : Nat)
    (input : s ≤ k*d*d) (small : k*d*d < 4*h*h) :
    ¬ (4*h*h ≤ s) := by omega

theorem growth (e q : Int) (epsilon : 0 < e) (small : 8*e < q) :
    0 < e ∧ 0 < -q - 4*e + 2*q - 4*e := by omega
#print axioms witness
end Slab
