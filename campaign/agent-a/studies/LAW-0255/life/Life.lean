import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Life

-- Internal transfer cancels at fixed Jordan volume.
theorem transfer (a b r j t k : ℝ) :
    (-(3*j+k)*a + (k*a-(3*j+k)*r) + (k*r-j*(4*b-t))) =
    -j*(3*(a+r)+4*b-t) := by ring

-- Equal widths k. Real and imaginary numerators after clearing k - i.
theorem split (k f : ℝ) :
   ((4-f)*k)^2+(-3:ℝ)^2 = 9+(4-f)^2*k^2 := by ring

theorem strict_control (x y f : ℝ) (hf : f < 1) (h : x < y) :
    (9+(4-f)^2*x)*(1+y) < (9+(4-f)^2*y)*(1+x) := by
  have hp : 0 < (1-f)*(7-f)*(y-x) :=
    mul_pos (mul_pos (by linarith) (by linarith)) (by linarith)
  linarith only [hp]

theorem prefit_exclusion (x f s : ℝ) (hx : 0 ≤ x) (hf : f < 1) (hs : s ≤ 1) :
    s*(9+(4-f)^2*x) < (4-f)^2*(1+x) := by
  have h₁ : 0 < (1-f)*(7-f) := mul_pos (by linarith) (by linarith)
  have h₂ : 0 ≤ (1-s)*(9+(4-f)^2*x) := mul_nonneg (by linarith) (by positivity)
  linarith only [h₁, h₂]

-- Single scalar normal log likelihood is locally blind to a rate/scale trade.
theorem null_direction (u v t : ℝ) : u*(t*v)+v*(-t*u) = 0 := by ring

theorem fisher_det (u v w : ℝ) :
    (w*u*u)*(w*v*v)-(w*u*v)^2 = 0 := by ring
#print axioms transfer
#print axioms split
#print axioms strict_control
#print axioms prefit_exclusion
#print axioms null_direction
#print axioms fisher_det
end Life
