import Std
namespace Mix
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem angular (a y : Int) :
    y+(1-2*a)*(a+(1-a)*y-2*y) -
    (1-2*a)*(a-(1+2*a)*y-(1-a)*y*y) =
    (1-a)*y*(1+2*a+(1-2*a)*y) := by poly

theorem defect (c r : Int) :
    (c+r)*(c+r)-(c*c-1) = 1+r*r+2*r*c := by poly

theorem bridge (x y d : Int) :
    x*(3*d*(x-y))*16+y*(16*(y-x))*(3*d) =
    48*d*(x-y)*(x-y) := by poly

theorem characteristic (z k : Int) :
   (16-z)*(48-z)-16*3*(16-3*k) = z*z-64*z+144*k := by poly

theorem beta (a b k : Int) :
   (302*a+24*k*b)-(302*b+24*k*a) = (302-24*k)*(a-b) := by poly

theorem rank (k : Int) (h : 0 ≤ k) (j : k ≤ 5) : 0 < 302-24*k := by omega

#print axioms angular
#print axioms defect
#print axioms bridge
#print axioms characteristic
#print axioms beta
#print axioms rank
end Mix
