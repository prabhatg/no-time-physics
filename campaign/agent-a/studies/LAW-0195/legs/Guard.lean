import Std
namespace Waveguide
-- For an anchored two-step path the Cauchy inequality follows by a square.
-- These statements apply to rational amplitudes after clearing denominators.
theorem chain (a b x y : Int) :
    (a+b)*(a*x*x+b*y*y)-a*b*((x+y)*(x+y)) = (a*x-b*y)*(a*x-b*y) := by
  simp only [Int.sub_eq_add_neg,Int.add_mul,Int.mul_add,Int.mul_neg,Int.neg_mul,Int.neg_neg,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  <;> simp only [← Int.mul_assoc] <;> omega
theorem layer (x y : Int) :
    110*(x-y)*(x-y)+11*y*y-10*x*x = (10*x-11*y)*(10*x-11*y) := by
  simp only [Int.sub_eq_add_neg,Int.add_mul,Int.mul_add,Int.mul_neg,Int.neg_mul,Int.neg_neg,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  <;> simp only [← Int.mul_assoc] <;> omega
-- One off-diagonal edge in the weighted Dirichlet identity.
theorem edge (x y v w t : Int) :
   t*v*w*(x*x+y*y)-2*t*(v*x)*(w*y)=t*v*w*(x-y)*(x-y) := by
  simp only [Int.sub_eq_add_neg,Int.add_mul,Int.mul_add,Int.mul_neg,Int.neg_mul,Int.neg_neg,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  <;> simp only [← Int.mul_assoc] <;> omega
#print axioms chain
#print axioms layer
#print axioms edge
end Waveguide
