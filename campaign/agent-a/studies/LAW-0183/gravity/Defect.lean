import Std
namespace Defect
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem normal (b h d : Int) : b*h+d-b*h=d := by omega
theorem equal (b k h d a : Int) :
 b*h*(k*h+a)-k*h*(b*h+d)=h*(b*a-k*d) := by poly
theorem wall (v z s h k : Int) :
 (v*(h+k)+s+z)-(v*h+s+z)=v*k := by poly
theorem discriminant (x r : Int) :
 (1+(1-2*r)*x)*(1+(1-2*r)*x)-4*(1-r)*(1-r)*x=
 (1-x)*(1-(1-2*r)*(1-2*r)*x) := by poly
theorem bridge (x r : Int) :
 (1-(1-2*r)*x)*(1-(1-2*r)*x)-(1-x)*(1-(1-2*r)*(1-2*r)*x)
 =4*r*r*x := by poly
theorem ghost (d b : Int) (h : b<0) : b+d*0<0 := by simpa using h
theorem contact (q b d : Int) :
 2*b*q+d*q*q=q*(2*b+d*q) := by poly
#print axioms normal
#print axioms equal
#print axioms wall
#print axioms discriminant
#print axioms bridge
#print axioms ghost
#print axioms contact
