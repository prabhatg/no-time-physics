import Mathlib

namespace L414
open Matrix

theorem sameCone (t x y z : ℝ) :
    0 < t ∧ x^2+y^2+z^2 ≤ t^2 ↔
    0 < t ∧ (-x)^2+(-y)^2+(-z)^2 ≤ t^2 := by simp

theorem oppositeSpin (x y z a b c : ℝ) :
    x*(-a)+y*(-b)+z*(-c) = -(x*a+y*b+z*c) := by ring

theorem unidentifiable (score : ℝ) (h : score = -score) :
    score = 0 := by linarith

variable {n : Type} [Fintype n] [DecidableEq n]

-- Two frame maps, their inverses, and two gain matrices.
theorem determinant (L Li R Ri U D : Matrix n n ℂ)
    (hl : L * Li = 1) (hr : Ri * R = 1) :
    ((L * U * Ri) * (R * D * Li)).det = U.det * D.det := by
  have h1 : L.det * Li.det = 1 := by rw [← det_mul, hl, det_one]
  have h2 : Ri.det * R.det = 1 := by rw [← det_mul, hr, det_one]
  simp only [det_mul]
  calc
    _ = U.det * D.det * (L.det*Li.det) * (Ri.det*R.det) := by ring
    _ = _ := by rw [h1,h2]; ring

theorem reverse (L R : Matrix n n ℂ) :
    (Lᴴ * R)ᴴ = Rᴴ * L := by simp

-- The two linear trace constraints force the imaginary diagonal onto a line.
theorem line (u c t x y z : ℝ)
    (h : u*x+c*y+t*z=0) (k : c*t*x+u*t*y+u*c*z=0) :
    c*(t^2-u^2)*x = -u*(t^2-c^2)*y ∧
    c*(t^2-u^2)*z = -t*(c^2-u^2)*y := by
  constructor
  · linear_combination t*k - u*c*h
  · linear_combination c*t*h - u*k

theorem productImag (a b c x y z : ℝ) :
    (a*b-x*y)*z+(a*y+b*x)*c =
    x*b*c+y*a*c+z*a*b-x*y*z := by ring

-- det(A+eB) and det(B+eA) have reversed coefficients.
theorem leakage (a b c d e : ℂ) :
    (a+b*e+c*e^2+d*e^3)*(d+c*e+b*e^2+a*e^3) =
    a*d+(a*c+b*d)*e+(a*b+b*c+c*d)*e^2+
    (a^2+b^2+c^2+d^2)*e^3+(a*b+b*c+c*d)*e^4+
    (a*c+b*d)*e^5+a*d*e^6 := by ring

#print axioms sameCone
#print axioms oppositeSpin
#print axioms unidentifiable
#print axioms determinant
#print axioms reverse
#print axioms line
#print axioms productImag
#print axioms leakage
end L414
