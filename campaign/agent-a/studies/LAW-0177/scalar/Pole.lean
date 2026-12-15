import Std
namespace Pole
set_option maxHeartbeats 3000000
theorem n2 : (2 : Int) = 1+1 := by decide
theorem n3 : (3 : Int) = 1+1+1 := by decide
theorem n4 : (4 : Int) = 1+1+1+1 := by decide
theorem n8 : (8 : Int) = 1+1+1+1+1+1+1+1 := by decide
theorem n24 : (24 : Int) = 1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1 := by decide
theorem n27 : (27 : Int) = 1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1 := by decide
macro "expand177" : tactic => `(tactic|
  (simp only [n2, n3, n4, n8, n24, n27, Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
   all_goals omega))

-- 3 Q(x), denominator cleared
theorem moments (x : Int) :
  3-27*x+24*x*(x+1)-4*x*(x+1)*(x+2)=(1-2*x)*(1-x)*(3-2*x) := by expand177

-- Contraction of two radial Hessians in transverse plane
theorem transverse (x y a b u v : Int) :
  (2*a+4*x*x*b)*(2*u+4*y*y*v) + (2*a+4*y*y*b)*(2*u+4*x*x*v)
    -2*(4*x*y*b)*(4*x*y*v)
  = 8*a*u + 8*(x*x+y*y)*(a*v+b*u) := by expand177

-- d^4(A' - B) / c, d=1-f, a=f', b=f''
theorem axial (a b d : Int) :
  -(2*a*b*d+3*a^3) - (-(2*a*b*d+2*a^3)) = -(a^3) := by expand177

-- No regular extension of d^n J = K through d=0, K nonzero.
theorem singular {α : Type} [Zero α] [Mul α] (zmul : ∀ x : α, 0*x=0)
    (d k : α) (hd : d=0) (hk : k ≠ 0) : ¬ ∃ j, d*j=k := by
  rintro ⟨j,h⟩
  rw [hd,zmul] at h
  exact hk h.symm

#print axioms moments
#print axioms transverse
#print axioms axial
#print axioms singular
end Pole
