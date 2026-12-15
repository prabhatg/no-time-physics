import Std
namespace Port
set_option maxHeartbeats 8000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem ports (u l d : Int) :
 d*d+l*l+u*u+2*u*l=d*d+(u+l)*(u+l) := by poly

theorem tag (s y : Int) :
 (s+y)+(s-y)+(s-y)+(s+y)=4*s ∧ (s+y)-(s-y)=2*y := by omega

theorem tie (a b x y : Int) :
 (a*(x+y)-(a*y+b*x))*y=((a*y+b*x)-b*(x+y))*x := by poly

theorem residue (p d g : Int) :
 p*(1-g*d)+g*d*p=p := by poly

theorem curvature (c : Int) :
 ((2-c)*(2-c)-1)*c*(2+c) - 3*(1-c*c)=
 (1-c)*(1-c)*(c*c-3) := by poly

theorem lead (e o : Int) :
 2*e*(16-e)-(e-o)*(16-2*e)=e*(16-o)+o*(16-e) := by poly

theorem attenuation (u l : Int) :
 (u+l)*(u+l)-4*u*l=(u-l)*(u-l) := by poly

theorem response (e b o : Int) :
 (e-o)*(e-o)*b*(16-b) - (b-o)*(b-o)*e*(16-e)=
 (e-b)*(16*e*b-2*e*b*o-16*o*o+o*o*(e+b)) := by poly

theorem distinguish (x y d : Int) (h : 0 ≤ d) (s : 2*d < x-y) : y+d < x-d ∧ y < x := by omega

#print axioms curvature
#print axioms response
end Port
