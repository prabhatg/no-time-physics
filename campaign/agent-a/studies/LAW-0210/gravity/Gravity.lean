import Std

namespace Curvature
-- Independent integer representatives after clearing units.
theorem improvement (Q ξ k : Int) (h : Q=0) : ξ*Q*k=0 := by simp [h]
theorem finite_test (Q ξ k : Int) (h : Q ≠ 0) (p : k ≠ 0)
    (z : ξ*Q*k=0) : ξ=0 := by
  simp [Int.mul_eq_zero,h,p] at z
  exact z
theorem nullDirection (u v t : Int) :
    19*(u+33*t)+33*(v-19*t) = 19*u+33*v := by omega
theorem exactRatioNull (a b e : Int) (h : 2*(a-b)=e*(a+b))
    (n : a+b ≠ 0) (s : a=b) : e=0 := by
  have eq : e*(a+b)=0 := by rw [←h,s];simp
  simp [Int.mul_eq_zero,n] at eq
  exact eq
#print axioms improvement
#print axioms finite_test
#print axioms nullDirection
#print axioms exactRatioNull
end Curvature
