import Std
namespace Bulk
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Integer polynomial identities after clearing denominators.
theorem projection (r : Int) :
  6*r*(1-3*r*r)+(1+r*r)*(4+2*r) =
    4*(1-r)*(1+3*r+4*r*r) := by poly

theorem coupled (r : Int) :
  2*(1+3*r+4*r*r)+(1+r)*(1+r)*(1+r) =
    3+9*r+11*r*r+r*r*r := by poly

theorem remainder (r : Int) :
  3*(1+r*r)*(1+r)*(1+r)-r*(3+9*r+11*r*r+r*r*r) =
    (1-r)*(-2*r*r*r+3*r*r+6*r+3) := by poly

theorem screen (r : Int) : r*r+1-2*r=(r-1)*(r-1) := by poly

theorem diagonal (a b x y z w : Int) :
  a*(x*x+y*y+z*z+w*w)+b*((x+y)+(z+w))*((x+y)+(z+w)) =
  a*(y*y+x*x+w*w+z*z)+b*((y+x)+(w+z))*((y+x)+(w+z)) := by poly

#print axioms projection
#print axioms coupled
#print axioms remainder
#print axioms screen
#print axioms diagonal
end Bulk
