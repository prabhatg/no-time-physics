import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Passage
def diff (f : ℝ → ℝ) := f 5 - 5*f 4 + 10*f 3 - 10*f 2 + 5*f 1 - f 0
theorem quartic (a b c d e : ℝ) :
  diff (fun x => a*x^4+b*x^3+c*x^2+d*x+e) = 0 := by unfold diff; ring
theorem budget (f : ℝ → ℝ) (A : ℝ) (h : ∀ i : ℕ, i ≤ 5 → |f i| ≤ A) :
    diff f ≤ 32*A := by
  unfold diff
  have a := abs_le.mp (h 0 (by decide))
  have b := abs_le.mp (h 1 (by decide))
  have c := abs_le.mp (h 2 (by decide))
  have d := abs_le.mp (h 3 (by decide))
  have e := abs_le.mp (h 4 (by decide))
  have g := abs_le.mp (h 5 (by decide))
  norm_num at a b c d e g
  linarith
theorem blocking (r e v : ℝ) (he : 0 ≤ e) (hv : 1 < v) : 1 < r^2+e+v := by
  nlinarith [sq_nonneg r]
theorem wronskian (a b x y w : ℝ) :
    x*y+a*(-w*b)-y*x-b*(-w*a)=0 := by ring
theorem mode_energy (a b x y w : ℝ) (h : a*y-b*x = -1/2) :
    x^2+y^2+w^2*(a^2+b^2)-w = (x-w*b)^2+(y+w*a)^2 := by
  linear_combination -2*w*h
theorem mode_work (a b x y w dw : ℝ) :
  x*(-w^2*a)+y*(-w^2*b)+w^2*(a*x+b*y)+w*dw*(a^2+b^2)-dw/2 =
    dw*(w*(a^2+b^2)-1/2) := by ring
theorem reciprocal (k d v f : ℝ) (h : 2*k*d = -f) :
    2*k*v*d+f*v=0 := by linear_combination v*h
theorem energy_bound (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    x^2+y^2 ≤ (x+y)^2 := by nlinarith [mul_nonneg hx hy]
end Passage
#print axioms Passage.quartic
#print axioms Passage.budget
#print axioms Passage.blocking
#print axioms Passage.wronskian
#print axioms Passage.mode_energy
#print axioms Passage.mode_work
#print axioms Passage.reciprocal
#print axioms Passage.energy_bound
