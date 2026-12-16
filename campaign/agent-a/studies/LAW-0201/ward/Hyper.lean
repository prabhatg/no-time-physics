import Std
namespace Hyper

-- Real symmetric quadratic coefficient, applied independently to real sources.
theorem positiveMinor (a b d x y : Int) :
    a*(d*x*x - (b*x*y + b*x*y) + a*y*y) =
      (a*y-b*x)*(a*y-b*x)+(a*d-b*b)*x*x := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm]
  omega

-- Contact or massive exchange. The response has coefficient a + c/(s+z).
-- After clearing common denominators the weights sum to 1/a.
theorem resonance (a c s z : Int) :
    a*(a*s+c)*(z+s) = a*s*(a*(z+s)+c) + a*c*z := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- Complex bilinear O=(mu1+i mu2)/2, equal real diagonal correlators.
theorem triplet (z d m n b : Int) (ward : z=d) (i : m=d) (j : n=d)
    (c : 4*b=m+n) : z=2*b := by omega

-- h = gamma^2 and l = (P/2)^2. t and p are transverse and axial
-- momentum squares. Same factor in energy Hessian and field denominator.
theorem anisotropy (h l t p : Int) (mass : h=1+l) :
    h*(t+p)-l*p = h*t+p := by
  rw [Int.mul_add, mass, Int.add_mul 1 l p, Int.one_mul]
  omega

theorem equalExchange (h l : Int) (mass : h=1+l) :
    (h-l)+1=2 := by omega

-- Complete the Coulomb ground-state square after integration by parts.
theorem square (x y a : Int) :
    (x+a*y)*(x+a*y) =
      x*x + (a*x*y+a*x*y) + a*a*y*y := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- Isotropic trial family b*k^2 - 2*a*k. Exactly optimized at b*k=a.
theorem trial (b k a : Int) :
    b*(b*k*k - (a*k+a*k)) + a*a = (b*k-a)*(b*k-a) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm]
  omega

#print axioms positiveMinor
#print axioms resonance
#print axioms triplet
#print axioms anisotropy
#print axioms equalExchange
#print axioms square
#print axioms trial
end Hyper
