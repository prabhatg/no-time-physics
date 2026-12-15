import Std
namespace LocalSpeed

-- Bound on each axis at mass offset one third implies the full
-- cubic result. Here m is the total offset, in cleared units.
theorem diagonal (m x y z h i j : Int)
    (a : 3*h < m+3*x) (b : 3*i < m+3*y) (c : 3*j < m+3*z) :
    h+i+j < m+x+y+z := by omega

-- Preserve the bare matter velocity when varying the second cosine.
theorem sameMoment (a b h : Int) : (a-4*h)+4*(b+h)=a+4*b := by omega

-- The convex interpolation remainder of the squared derivative.
theorem remainder (p q x y : Int) :
    (p+q)*(p*(x*x)+q*(y*y))-(p*x+q*y)*(p*x+q*y)=
    p*q*((x-y)*(x-y)) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
    Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

theorem nonnegative (p q : Nat) (x y : Int) :
    0 ≤ ((p:Int)+q)*((p:Int)*(x*x)+q*(y*y))-
      ((p:Int)*x+q*y)*((p:Int)*x+q*y) := by
  rw [remainder]
  apply Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega))
  by_cases h : x<y
  · rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg (by omega) (by omega)
  · exact Int.mul_nonneg (by omega) (by omega)
#print axioms diagonal
#print axioms sameMoment
#print axioms remainder
#print axioms nonnegative
end LocalSpeed
