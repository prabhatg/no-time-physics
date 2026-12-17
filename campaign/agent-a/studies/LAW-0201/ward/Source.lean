import Std
namespace Shift

-- Expand a shifted Gaussian. x is a field component, y its source.
theorem source (x y : Int) :
    (x-y)*(x-y)=x*x-(x*y+x*y)+y*y := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_comm]
  omega

-- The common term after expressing a-a^2/(a+z) over one denominator.
theorem screen (a z : Int) :
    a*(a+z)-a*a=a*z := by
  rw [Int.mul_add];omega

-- Cross-multiplied transformation on the discontinuity.
theorem discontinuity (a u v : Int) :
    (a*u)*(a+v)-(a*v)*(a+u) = a*a*(u-v) := by
  simp only [Int.mul_sub, Int.mul_add, Int.mul_comm, Int.mul_left_comm,
    Int.mul_assoc]
  omega

-- Adding constant bare inverse kinematics to a pole translates its edge.
theorem shift (a c t r : Int) (h : a*r=a*t+c) (z : Int) :
    a*(z+r)=a*(z+t)+c := by
  rw [Int.mul_add, Int.mul_add a z t,h]
  omega

#print axioms source
#print axioms screen
#print axioms discontinuity
#print axioms shift
end Shift
