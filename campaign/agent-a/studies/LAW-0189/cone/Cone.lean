import Std
namespace Cone
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem photon_gap (x y z : Int) :
 2*(x+y+z)+(x+y+z)*(x+y+z)-
 (x*(2-x)+y*(2-y)+z*(2-z)) =
 (x+y+z)*(x+y+z)+x*x+y*y+z*z := by poly

theorem carrier_denominator (a b : Int) :
 (3*a-2*b)*(3*a-2*b)-b*b =
 (3*a-b)*(3*a-3*b) := by poly

theorem three_axes (u v w : Int) :
 (u+v+w)*(u+v+w)-(u*u+v*v+w*w)=2*(u*v+v*w+w*u) := by poly

theorem spectral_zero (c d x y : Int) :
 (c-d*x)*y+d*(x*y)=c*y := by poly

theorem mask (x y : Int) :
 (x-y)*(x-y)=x*x+y*y-2*x*y := by poly

theorem aliases : 48%(2*4)=0 ∧ 48%(2*6)=0 ∧ 48%(2*8)=0 ∧ 48%(2*10)=8 := by decide

theorem narrow (lo hi : Int) (p : lo ≤ hi) (q : hi ≤ 93806933119) :
 lo < 99000000000 := by omega

#print axioms photon_gap
#print axioms spectral_zero
#print axioms aliases
end Cone
