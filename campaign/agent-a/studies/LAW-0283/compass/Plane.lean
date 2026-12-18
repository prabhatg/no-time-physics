import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Plane

theorem shift (b c d : ℝ) (cross : c=128) :
    b+2*c+d ≠ b-2*c+d := by linarith

theorem quadratic : (4:ℝ)*640/2-2560/2=0 := by norm_num

theorem cumulant (x : ℝ) :
    -8192*x - 2048*(-6*x) + 4096*(4*x) + 2048*(6*x) = 32768*x := by ring

theorem planeLift (t : ℝ) (h : t ≠ 0) :
    (0:ℝ) < -(-23789568*t^4)/24 := by
  linarith [pow_pos (sq_pos_of_ne_zero h) 2,
    show (t^2)^2 = t^4 by ring]

theorem cubic (t : ℝ) (ht : 0 < t)
    (r : ℝ) (small : r ≤ 131072*t^3) :
    -1572864*t^3/6+r < 0 := by linarith [pow_pos ht 3]

theorem diagonal (x y z : ℝ) :
    ((x+y+z)/2)^2 + ((x-y-z)/2)^2 + ((-x+y-z)/2)^2 + ((-x-y+z)/2)^2 =
      x^2+y^2+z^2 ∧
    ((x+y+z)/2)^3 + ((x-y-z)/2)^3 + ((-x+y-z)/2)^3 + ((-x-y+z)/2)^3 =
      3*x*y*z := by constructor <;> ring

theorem uniaxial (x y z : ℝ) :
    3*(3*x*y*z)^2 ≤ (x^2+y^2+z^2)^3 := by
  have h1 := mul_nonneg (sq_nonneg (x^2+y^2-2*z^2))
    (show 0 ≤ x^2+y^2+z^2/4 by linarith [sq_nonneg x, sq_nonneg y, sq_nonneg z])
  have h2 := mul_nonneg (sq_nonneg z) (sq_nonneg (x^2-y^2))
  linarith only [h1,h2]

#print axioms shift
#print axioms quadratic
#print axioms cumulant
#print axioms planeLift
#print axioms cubic
#print axioms diagonal
#print axioms uniaxial
end Plane
