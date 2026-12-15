import Std
namespace Refinement
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Diagonal source restriction C_i C_j and its adjoint preserve the Ward map.
theorem restrict_h (a b q r u v : Int) :
    a*b*(q*v+r*u) = (a*q)*(b*v)+(b*r)*(a*u) := by poly

theorem source (a b d q r s x y z : Int) :
    q*(a*d*x)+r*(b*d*y)+s*(d*d*z) =
    d*((a*q)*x+(b*r)*y+(d*s)*z) := by poly

-- The y component uses the same orbit as the z component.
theorem defect (u v : Int) :
    (0+u)-(v+v) = -((v+v)-(0+u)) := by omega

-- After factoring out the common sine, c=cos(r).
theorem nonadditive (c : Int) :
    c*(2+c)-(2+(2*c*c-1))= -(1-c)*(1-c) := by poly

-- Conserved symmetric soft vertex has v_i C_0=v_0 C_i.
theorem all_legs (v w t a b e : Int)
    (one : t*a=v*e) (two : t*b=w*e) :
    t*(b-2*a)=(w-2*v)*e := by
  rw [Int.mul_sub, two, ← Int.mul_assoc, Int.mul_comm t 2, Int.mul_assoc, one]
  poly

-- Surface response due to a symmetric center shift, before dividing by two.
theorem profile (t a : Int) :
    (t+a)*(t+a)+(t-a)*(t-a)=2*t*t+2*a*a := by poly

theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

-- Reflected two-band one-step form, positive norm factors cleared.
theorem reflected (x y : Int) : 0 ≤ x*x+y*y :=
  Int.add_nonneg (square x) (square y)

#print axioms restrict_h
#print axioms source
#print axioms defect
#print axioms nonadditive
#print axioms all_legs
#print axioms profile
#print axioms reflected
end Refinement
