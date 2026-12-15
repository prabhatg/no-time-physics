import Std
namespace Diamond
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Characteristic determinant for twice W minus λ times twice iΔ.
theorem paired (x y z q l : Int) :
    4*x*y-(4*z*z+(1-2*l)*q*((1-2*l)*q)) =
    4*(x*y-z*z)-q*q*(2*l-1)*(2*l-1) := by poly

-- Real congruence on a single covariance pair scales the determinant by det².
def quad (x y z a b : Int) := a*a*x+2*a*b*z+b*b*y
def cross (x y z a b c d : Int) := a*c*x+(a*d+b*c)*z+b*d*y
theorem congruence (x y z a b c d : Int) :
    quad x y z a b * quad x y z c d -
    cross x y z a b c d * cross x y z a b c d =
    (a*d-b*c)*(a*d-b*c)*(x*y-z*z) := by
  unfold quad cross
  poly

-- Charge of the pair changes by det, so its square has the same factor.
theorem skew (q a b c d : Int) :
    a*q*d-b*q*c=(a*d-b*c)*q := by poly

-- Endpoint compensation for the transported outer count.
theorem outer (b c j r : Int) (tail : c*j=b*(1-r*r)) :
    1+b-c*j=1+b*r*r := by rw [tail]; poly

-- Ten times the derivative of the angular time-moment polynomial.
theorem angular (y : Int) :
  30*y*y-60*y*y*y+30*y*y*y*y = 30*y*y*(1-y)*(1-y) := by poly

-- First variations times 15/R² for area, 10/R² for spatial volume.
theorem spatial_constraint (u v : Int) :
    (-u+9*v)-(-u+3*v) = 6*v := by omega

theorem trace_residual (u v : Int) :
    (-u+9*v)-6*v=0 ↔ u=3*v := by omega

theorem dilation (a b : Int) :
    3*(a+2*b)-2*(3*b)=3*a := by omega

#print axioms paired
#print axioms congruence
#print axioms skew
#print axioms outer
#print axioms angular
#print axioms spatial_constraint
#print axioms trace_residual
#print axioms dilation
end Diamond
