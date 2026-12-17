import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
namespace Rival

-- The weighted anomaly of a spectral group for a fixed positive profile.
-- x includes log(profile/μ²) and the common subtraction, y=log 2.
theorem dyadic (x y : ℝ) :
    16*x+4^2*(x+2*y)=8*2^2*(x+y) := by ring

theorem moments (t : ℝ) :
    32-64*t+42*t^2-11*t^3+t^4 = (t-1)*(t-2)*(t-4)^2 := by ring

theorem robust (x y : ℝ) :
    32*x+42*4^2*(x+2*y)+16^2*(x+4*y)=
    64*2^2*(x+y)+11*8^2*(x+3*y) := by ring

-- D+tB-lambda I with central diagonal h, spacing d, off diagonals tr,tr,tq.
def det (h d t r q : ℝ) :=
    (h-d)*(h*(h+d)-(t*r)^2)-t*r*(t*r*(h+d)-t*r*t*q)
    + t*q*((t*r)^2-h*t*q)
theorem expansion (h d t r q : ℝ) :
    det h d t r q = h*(h^2-d^2)-h*t^2*(2*r^2+q^2)+2*t^3*(r^2*q) := by
  unfold det
  ring

theorem collision (h d t q : ℝ) (hq : 5*q^2=2) :
    det h d t 1 (4*q) = det h d t 2 q := by
  rw [expansion,expansion]
  linear_combination -3*h*t^2*hq

theorem farLimit (h d t q : ℝ) (hq : q^2=2) :
    det h d t 0 q = det h d t 1 0 := by
  rw [expansion, expansion]
  linear_combination -h*t^2*hq

-- The only open off-diagonal scalar pair has squared masses 8 and 9.
theorem phaseSpace :
  ((35-8-9)^2-4*8*9:ℝ)=6^2 := by norm_num

theorem offDiagDifference (b : ℝ) :
  (16*b+2*(6/35)*2^2) - (16*b+2*(6/35)*1^2) = 36/35 := by ring

end Rival
#print axioms Rival.dyadic
#print axioms Rival.moments
#print axioms Rival.robust
#print axioms Rival.expansion
#print axioms Rival.collision
#print axioms Rival.farLimit
#print axioms Rival.phaseSpace
#print axioms Rival.offDiagDifference
