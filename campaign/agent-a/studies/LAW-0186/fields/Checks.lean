import Std
namespace Fields
set_option maxHeartbeats 6000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Endpoint phase changes of a path and the returning Green function.
theorem compensated (o s x y : Int) :
   o - s + (s - x) + (x - y) + (y - o) = 0 := by omega

-- A static energy offset cancels in the difference of energies.
theorem linearDifference (u v a : Int) :
   u+a - (v+a) = u-v := by omega

-- The squared-energy difference does depend on the offset.
theorem ambiguity (u v a : Int) :
   (u+a)*(u+a) - (v+a)*(v+a) - (u*u-v*v) = 2*a*(u-v) := by poly

-- Reflection about a conditional mean leaves squared distance invariant.
theorem reflection (x m : Int) :
   (2*m-x-m)*(2*m-x-m) = (x-m)*(x-m) := by poly

#print axioms ambiguity
#print axioms reflection
end Fields
