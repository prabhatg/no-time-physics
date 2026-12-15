import Std
namespace Tensor
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- The diagonal curvature insertion annihilates a pure linearized gauge mode.
theorem curvature (a b u v : Int) :
  a*a*(2*b*v)+b*b*(2*a*u)-2*a*b*(a*v+b*u)=0 := by poly

-- Division of the constraint numerator, n(-1)=u(-1)^2.
theorem contact (a b c x y s : Int) :
  (a*s*s+b*s+c)-(x*s+y)*(x*s+y) =
  (s+1)*((a-x*x)*s+(c-y*y))-(a-b+c-(y-x)*(y-x))*s := by poly

-- Complete the square in either the time or gradient quadratic form.
theorem square (h u r d : Int) :
  h*h+2*d*h*u+r+d*d*u*u=(h+d*u)*(h+d*u)+r := by poly

-- Characteristic equation at axial wave number squared q and frequency squared w.
theorem roots (q w d : Int) :
  (q-w)*(q-w)-d*(q*q+w*w) = (1-d)*(q*q+w*w)-2*q*w := by poly
theorem split (q d : Int) :
  (q-q)*(q-q)-d*(q*q+q*q) = -(2*d*q*q) := by poly

-- A signed lapse wave on adjacent pairs of vertices.
theorem lapse (a : Int) : (-a)+a-2*a= -2*a := by omega

-- A constant shift in the vacuum action leaves differences at equal volume invariant.
theorem vacuum (l r c n : Int) : (l+c*n)-(r+c*n)=l-r := by omega
#print axioms curvature
#print axioms contact
#print axioms square
#print axioms roots
#print axioms split
#print axioms lapse
#print axioms vacuum
end Tensor
