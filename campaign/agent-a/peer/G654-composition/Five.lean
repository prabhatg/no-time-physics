import Std

namespace Five
/- Twice the five residuals, scaled by n², for count C values
   u/n, v/n, x/n, y/n and z/n at sqrt 2, sqrt 3, 2, 3 and 4. -/
theorem identity (u v x y z n : Int) :
    2*((x-n)*(x-2*n)) =
      4*((n*n+y*n-2*(u*u))-(2*(x*n)-2*(u*u))) +
      2*((x*n+z*n-2*(v*v))-(2*(y*n)-2*(v*v))) -
        (2*(z*n)-2*(x*x)) := by
  have twice (d : Int) : 2*d = d+d := by omega
  have four (d : Int) : 4*d = d+d+d+d := by omega
  simp only [four, twice]
  simp only [ Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul,
    Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega
end Five
