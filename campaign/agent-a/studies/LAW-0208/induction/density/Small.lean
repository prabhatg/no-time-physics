import Std
namespace Small

-- Sum of the change to a bounded family, integer arithmetic in common units.
theorem triangle (x y a b : Int) (hx : -a ≤ x ∧ x ≤ a) (hy : -b ≤ y ∧ y ≤ b) :
    -(a+b) ≤ x+y ∧ x+y ≤ a+b := by omega
theorem small (c ε n : Int) (pos : ε ≥ 1) (hc : c ≥ 0) (hn : n>c) :
    c < ε*n := by
  have h := Int.mul_le_mul_of_nonneg_right pos (show n≥0 by omega)
  rw [Int.one_mul] at h
  omega
theorem large (n m k r : Int) (hn : n>m+r)
    (hk : k ≥ n-m) : k>r := by omega
theorem matched (x y t e z : Int) (h : x+y=0) :
    (t+e*x)+(z+e*y)=t+z := by
  have eq : y = -x := by omega
  rw [eq, Int.mul_neg]
  omega
#print axioms triangle
#print axioms small
#print axioms large
#print axioms matched
end Small
