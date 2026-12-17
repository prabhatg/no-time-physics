import Std
namespace Lens
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Area in normalized null coordinates of the common past. First combine
-- the two single cuts and add back their intersection. Clear x*y*(x*y-1).
theorem lens_area (x y : Int) :
    3*x*y*(x*y-1)-2*y*(x*y-1)-2*x*(x*y-1)+2*(2*x*y-y-x) =
      x*y*(3*x*y-2*x-2*y+1) := by poly

-- Products of null-coordinate differences reconstruct squared length
-- times the common null rectangle.
theorem spacelike (u v U V : Int) :
    (U*v-u*v)*(u*V-u*v)=u*v*(U-u)*(V-v) := by poly

theorem lens_derivative (x y z : Int) :
    (4*z*z*z-6*(x+y)*z*z+6*x*y*z)*(x*y-z*z)
      +2*z*(z*z*z*z-2*(x+y)*z*z*z+3*x*y*z*z)
    = 2*z*(x-z)*(y-z)*(3*x*y-z*z) := by poly

theorem far_endpoint (x y : Int) :
    x*x*(x*x-2*(x+y)*x+3*x*y) = x*x*(x*y-x*x) := by poly

theorem equal_age (x z : Int) :
    (z*z-2*(x+x)*z+3*x*x)*(x+z) = (3*x-z)*(x*x-z*z) := by poly

-- Half a grid step does not denote proper time.
theorem fixed_volume (n m : Int) :
    n*n+m*m-2*n*m=(n-m)*(n-m) := by poly

theorem lorentz_factor (t x c s : Int) :
    (c*t+s*x)*(c*t+s*x)-(s*t+c*x)*(s*t+c*x)
    = (c*c-s*s)*(t*t-x*x) := by poly

theorem counts_overlap (n x y c : Nat)
  (h : x+y ≤ n+c) (hx : c ≤ x) (hy : c ≤ y) :
  n=(n+c-x-y)+(x-c)+(y-c)+c := by omega

#print axioms lens_area
#print axioms spacelike
#print axioms lens_derivative
#print axioms far_endpoint
#print axioms equal_age
#print axioms fixed_volume
#print axioms lorentz_factor
#print axioms counts_overlap
end Lens
