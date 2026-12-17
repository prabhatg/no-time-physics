import Std
namespace Pulse
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem ward (s a b t : Int) : (a-s)+(t-a)-(b-s)-(t-b)=0 := by omega

theorem work (a b : Int) : (a-b)*(a+b)=a*a-b*b := by poly

theorem scatter (j b : Int) : j*(j+2*b)=(j+b)*(j+b)-b*b := by poly

theorem diamond_bound (a b c d : Int) :
  4*(a*a+b*b+c*c+d*d)-(a+b-c-d)*(a+b-c-d)=
  (a-b)*(a-b)+(a+c)*(a+c)+(a+d)*(a+d)+
  (b+c)*(b+c)+(b+d)*(b+d)+(c-d)*(c-d) := by poly

theorem screen (x y z a b c d e : Int) :
 (x*y-z*z)*e-a*(y*c-z*d)-b*(x*d-z*c) =
 x*(y*e-d*b)-z*(z*e-d*a)+c*(z*b-y*a) := by poly

theorem metric_cross (x y z w : Int) :
 (x-w)*(x-w)+(y-z)*(y-z)-(x-z)*(x-z)-(y-w)*(y-w)
 = 2*(y-x)*(w-z) := by poly

theorem negative (m : Int) (h : 0 < m) : 0-m < 0 := by omega

#print axioms work
#print axioms screen
#print axioms diamond_bound
end Pulse
