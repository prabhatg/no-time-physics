import Std
namespace Lapse
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- At a static face the derivative d w/dN at one is 5w for
-- spatial and −w for time-active. Empty-subset constants cancel.
theorem mean_response (x y : Int) :
    5*x - 2*y = 3*x + 2*(x-y) := by poly

-- Two active spatial components. 36*(A−2B+1) at reversal.
theorem mixed_reversal (x y : Int) :
    (6-2*x)*(6-2*y)-2*(6-x)*(6-y)+36 = 2*x*y := by poly

-- Collinear reversal: the momentum terms cancel.
theorem collinear (b h x : Int) :
    b-h*x+(b+h*x) = 2*b := by poly

-- Divided-difference numerator, v(s)=a+b s, squared poles allowed.
theorem two_lines (a b s x y : Int) :
    (a-b*x)*(s+y)-(a-b*y)*(s+x) = (a+b*s)*(y-x) := by poly

-- Co-moving pair speed with rest-energy subtraction.
theorem pair (e m : Int) :
    (2*e)*(2*e)-(2*m)*(2*m)=4*(e*e-m*m) := by poly

-- The valence left- and right-derivative terms in |G|².
theorem tangent (a b u v : Int) :
    ((a+u)*(a+u)+(b+v)*(b+v))-((a-u)*(a-u)+(b-v)*(b-v)) =
      4*(a*u+b*v) := by poly

theorem alternating (a b c d : Int) :
    (a+b)*(c+d)-(a-b)*(c-d)=2*(a*d+b*c) := by poly

theorem normalization : 2*(7*5-8: Int)=54 := by decide

#print axioms mean_response
#print axioms mixed_reversal
#print axioms collinear
#print axioms two_lines
#print axioms pair
#print axioms tangent
#print axioms alternating
#print axioms normalization
end Lapse
