import Std
namespace Hopping
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- The normal-axis photon and the wave with one electric component along the axis.
theorem cone (a b p q s : Int) :
    (a*s-b*q)*(a*s-a*p)-a*b*p*q = a*s*(a*s-a*p-b*q) := by poly

-- Rest-pole polynomial with e^E = R.
theorem rest (r : Int) : r*r - (r*r+1) + 1 = 0 := by omega

-- Wilson scalar-vector contraction.
theorem norm (d t j : Int) :
    4*t*t*d - 4*t*d*t + d*d*j = d*d*j := by poly

theorem slope (v m y : Int) :
    v*((m+v*y)*(1+y)-(m+v*(1+y))*(1-y)) =
    2*v*(m+v*y)*y+v*v*(y-1) := by poly

-- Projection of the normal and tangential logarithmic wave terms, cleared.
theorem exchange (r : Int) :
    -(1+r*r)*(2+4*r)-(r*r-3)*6 =
    4*(1-r)*(r*r+3*r+4) := by poly

theorem speed (r : Int) :
    2*r*(1-r)*(r*r+3*r+4)-(r*r-1)*(1+r)*(1+r) =
    (1-r)*(3*r*r*r+9*r*r+11*r+1) := by poly

theorem dual (r : Int) :
    2*(4*r+3*r*r+r*r*r)+(1+r)*(1+r)*(1+r) =
    3*r*r*r+9*r*r+11*r+1 := by poly

#print axioms cone
#print axioms exchange
#print axioms speed
end Hopping
