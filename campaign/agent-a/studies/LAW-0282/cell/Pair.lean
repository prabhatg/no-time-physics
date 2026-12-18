import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Cell

-- If the two R roots differ, each is a branching vertex of the XOR.
theorem branching (j t : ℤ) (low : j ≤ 2) (cap : t ≤ j) :
    2 ≤ 4+j-2*t := by omega

-- A doubled V root is saturated. A double curvature on a spoke would oversaturate it.
theorem saturated (n : ℤ) (h : 0 < n) : 8 < 2*4 + n := by omega

-- Chiral Schur determinant's scalar bracket.
theorem bracket (d x y u c : ℝ) :
    (d+u-x)*(d+u-y)+u*(x+y-2*c) =
    (d+u)^2-d*(x+y)+x*y-2*u*c := by ring

-- First-order u coefficient of the square.
theorem linear (a b u : ℝ) :
    (a+u*b+u^2)^2 = a^2+2*u*a*b+u^2*(b^2+2*a+2*u*b+u^2) := by ring

theorem cellSum :
    (60:ℝ) * (8/25)*(16/25)*(11/36) + 30*(4/1875) = 1432/375 ∧
    (1432:ℝ)/375-(8/5)*(96/5) = -10088/375 := by norm_num

#print axioms branching
#print axioms saturated
#print axioms bracket
#print axioms linear
#print axioms cellSum
end Cell
