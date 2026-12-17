import Std
namespace Shared

-- Continuum difference after clearing x^7
theorem radial (p x : Int) (h : x*x=1+p*p) :
    (p*p*p*p)*(p*p)-(p*p*p*p)*(x*x) = -(p*p*p*p) := by
  rw [h,Int.mul_add,Int.mul_one]
  omega

-- Antiderivative p^5/(5 x^5), derivative numerator after clearing 5x^7
theorem primitive (p x : Int) (h : x*x=1+p*p) :
    (5*p*p*p*p)*(x*x)-(5*p*p*p*p)*(p*p)=5*p*p*p*p := by
  rw [h,Int.mul_add,Int.mul_one]
  omega

-- two permutations for each unordered pair of squared velocities
theorem symmetrize (u v w : Int) :
   (5*u*v-u)+(5*v*u-v)+(5*v*w-v)+(5*w*v-w)+(5*w*u-w)+(5*u*w-u)
    = 2*(5*(u*v+v*w+w*u)-(u+v+w)) := by
  simp only [Int.mul_assoc,Int.mul_comm u v,Int.mul_comm v w,Int.mul_comm u w]
  omega

-- Absolute value of the imaginary part of a complex frequency
theorem imaginary (a b m v w : Int)
    (re : a*a-b*b=m+v-w) (cs : a*a*(b*b) ≤ v*w)
    (mass : m ≥ 0) (h : v ≥ 0) (g : w ≥ 0) : b*b ≤ w := by
  by_cases e : b*b > w
  · have r := Int.mul_pos (show 0 < a*a-v by omega) (show 0 < b*b by omega)
    have s := Int.mul_nonneg h (show 0 ≤ b*b-w by omega)
    rw [Int.sub_mul] at r
    rw [Int.mul_sub] at s
    omega
  · omega

#print axioms radial
#print axioms primitive
#print axioms symmetrize
#print axioms imaginary
end Shared
