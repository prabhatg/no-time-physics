import Std
namespace Stress
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Clear denominators. u,v stand for Kout, Kin, d for Q·J.
theorem stress (d j q h u v : Int) (em : d = u - v) :
  d*j - h*q*(u+v) = u*(j-h*q) - v*(j+h*q) := by rw [em]; poly

theorem telescope (a b c d x y z w : Int) :
  (a-x)*b*c*d + x*(b-y)*c*d + x*y*(c-z)*d + x*y*z*(d-w)
  = a*b*c*d-x*y*z*w := by poly

-- c = cos r, multiply the identity by a common denominator.
theorem elastic (c : Int) :
  c*(2+c) - (2+(2*c*c-1)) = -(1-c)*(1-c) := by poly

theorem trace_improvement (q r s t : Int) :
  q*(q*q - (q*q+r*r+s*s+t*t))+r*(q*r)+s*(q*s)+t*(q*t)=0 := by poly

-- On the two normalized quartic basis directions of ward.py,
-- use a common positive denominator 6n. Corner positivity requires 4u+v ≤ 6n
-- for both polarizations.
theorem corner (u v n : Int) (positive : n > 0)
    (pol1 : 2*u+v=4*n) (pol2 : u=2*n)
    (pos : 4*u+v ≤ 6*n) : False := by omega

#print axioms stress
#print axioms telescope
#print axioms elastic
#print axioms trace_improvement
#print axioms corner
end Stress
