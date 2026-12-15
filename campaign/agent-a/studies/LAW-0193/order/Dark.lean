import Std
namespace Dark
-- Once a basis of eigenvectors is fixed, the moments from diagonal
-- matrix elements use ordinary scalar weights. A dark direction with
-- a nonzero eigenvalue has vanishing weight. Zero modes are harmless
-- because moments start at power 1. Cleared integer version.
theorem zeroWeight (k w : Int) (h : k*w*k=0) : k*w=0 := by
  rcases Int.mul_eq_zero.mp h with z | z
  · exact z
  · rw [z,Int.zero_mul]
theorem moment {M : Type} [Mul M] [Zero M]
    (assoc : ∀ a b c : M, a*b*c=a*(b*c))
    (zero : ∀ a : M, a*0=0)
    (k w p : M) (h : k*w=0) : (p*k)*w=0 := by
  rw [assoc,h,zero]
-- Each visible eigenvalue contributes only one separable term.
theorem separable (x w : Int) (i j : Nat) :
    w*x^(i+j+1)=(w*x^i)*(x^j*x) := by
  have a : x^(i+j)=x^i*x^j := by
    induction j with
    | zero => simp
    | succ j ih => rw [← Nat.add_assoc,Int.pow_succ,ih,Int.pow_succ,Int.mul_assoc]
  rw [Int.pow_succ,a];simp only [Int.mul_assoc]
theorem capacity (h n dark : Nat)
    (sub : dark ≤ n) (rank : 2*h ≤ n-dark+1) (gate : n+1 < 2*h+20) :
    dark < 20 := by omega
#print axioms zeroWeight
#print axioms moment
#print axioms separable
#print axioms capacity
end Dark
