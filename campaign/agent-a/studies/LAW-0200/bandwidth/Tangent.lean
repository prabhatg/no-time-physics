import Std
namespace Cost

theorem cone (m n x : Int) (a : 0 ≤ m) (b : 0 ≤ x) (c : n*n ≤ m*m) :
    0 ≤ m*x+m*x+m*m-n*n := by
  have := Int.mul_nonneg a b
  omega

theorem tangent (x m y : Int) :
    x*x*((m+y)*(m+y)) - (m*m*(m+y)+(m*m+m*y+m*y)*(x-m))*(x+y) =
    y*y*((x-m)*(x-m)) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc,
    Int.mul_left_comm,Int.mul_comm]
  omega

set_option maxHeartbeats 1500000 in
theorem frequency (x m n : Int) :
    (m*m*(m*m+n*n)+(m*n*n+m*n*n)*(x-m))*(x*x+n*n)-x*x*((m*m+n*n)*(m*m+n*n)) =
    n*n*((x-m)*(x-m))*(m*x+m*x+m*m-n*n) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc,
    Int.mul_left_comm,Int.mul_comm]
  omega

#print axioms tangent
#print axioms frequency
#print axioms cone
end Cost
