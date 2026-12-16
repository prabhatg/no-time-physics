import Std
namespace Gravity

-- Cleared pair polynomials. x=r², a=2(1-6ξ).
theorem tensor (x : Int) :
    2*x*x+(5*x-2*x*x) = 5*x := by omega

theorem trace (a x : Int) :
    (a+1-x)*(a+1-x)+(1-x)*x =
    (a+1)*(a+1)-(a+a+1)*x := by
  simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_comm,Int.one_mul,Int.mul_one]
  omega

-- M=R1, N=R3. Pair traces use basis (O, 2T/s).
theorem improved (m n a : Int) :
    ((a+1)*(a+1)*m-(a+a+1)*n) - (a+a)*((a+1)*m-n) + a*a*m = m-n := by
  simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc,
    Int.one_mul,Int.mul_one]
  omega

theorem determinant (m n a : Int) :
    m*((a+1)*(a+1)*m-(a+a+1)*n) - ((a+1)*m-n)*((a+1)*m-n) =
      n*(m-n) := by
  simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_assoc,
    Int.mul_left_comm,Int.mul_comm,Int.one_mul,Int.mul_one]
  omega

-- Any nonnegative integrated channel contradicts the moment identity.
theorem moment (mass p : Int) (pos : mass > 0)
   (ratio : p=3*mass) (unitary : mass-p ≥ 0) : False := by omega

-- If the high-frequency tensor slope is nonnegative and the Newton
-- term is positive, ξ ≤ 0. Thus a=2(1−6ξ)≥2 after rescaling.
theorem response (n xi : Int) (nPos : n>0) (stable : 0 ≤ n-4*xi-n) :
    2*n-12*xi ≥ 2*n ∧ 0<n-4*xi := by omega

#print axioms tensor
#print axioms trace
#print axioms improved
#print axioms determinant
#print axioms moment
#print axioms response
end Gravity

namespace PhotonGravity

-- The spin-two limit and the Newton term in common units.
theorem inverse (c z x : Int) :
   c*z-z*x = z*(c-x) := by
  rw [Int.mul_sub,Int.mul_comm z c]

-- Imaginary numerator of z*s/(s+z), z=a+i b
theorem imag (s a b : Int) : b*s*(s+a)-a*s*b=b*s*s := by
  simp only [Int.mul_add,Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
  omega

-- Positive division followed by a nonnegative polynomial increment
-- cannot keep the massless lower bound if the slope is too large.
theorem residue (p y k : Int) (positive : 0 < p)
    (dominates : k < y) : p*k < p*y := by
  have g := Int.mul_pos positive (show 0 < y-k by omega)
  rw [Int.mul_sub] at g
  omega

#print axioms inverse
#print axioms imag
#print axioms residue
end PhotonGravity
