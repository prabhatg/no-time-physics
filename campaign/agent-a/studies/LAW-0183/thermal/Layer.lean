import Std
namespace Layer
set_option maxHeartbeats 2000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem gapAverage (x y a b : Int) :
 (a+b)*x-(a*x+b*y)=b*(x-y) := by poly

theorem bandEdge (x p z : Int) :
  (p+x*z-x)*(p+x*z+x)=(p+x*z)*(p+x*z)-x*x := by poly

theorem screen (r z : Int) :
 (1+r*z)*(1+r*z)-z*(1+r)*(1+r)=(1-z)*(1-r*r*z) := by poly

theorem strictBound (r z : Int) :
 (1-r*z)*(1-r*z)-(1-z)*(1-r*r*z)=z*(1-r)*(1-r) := by poly

theorem parityEdge (x h k : Int) :
 x*h*h*(1+x*k*k)-x*k*k*(1+x*h*h)=x*(h-k)*(h+k) := by poly

theorem thermalConstraint (a b d : Int) :
 a*d*b-b*d*a=0 := by poly

#print axioms gapAverage
#print axioms bandEdge
#print axioms screen
#print axioms strictBound
#print axioms parityEdge
#print axioms thermalConstraint
