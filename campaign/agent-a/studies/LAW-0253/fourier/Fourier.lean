import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Release
-- Real and imaginary parts after the product rule.  k = 3h/2.
theorem frame (t k c s d v g : ℝ) :
  (k*t*(c*d-s*v)+t*(-s*d+c*(v-g)-c*v-s*(-d-2*k*v)) =
   -t*c*g+k*t*(c*d+s*v)) ∧
  (k*t*(s*d+c*v)+t*(c*d+s*(v-g)-s*v+c*(-d-2*k*v)) =
   -t*s*g+k*t*(s*d-c*v)) := by constructor <;> ring

theorem energy (t c s d v : ℝ) (h : c^2+s^2=1) :
   (t*(c*d-s*v))^2+(t*(s*d+c*v))^2=t^2*(d^2+v^2) := by
  calc
    _ = t^2*(d^2+v^2)*(c^2+s^2) := by ring
    _ = _ := by rw [h, mul_one]

theorem normRate (t d v k g : ℝ) :
  2*k*t^2*(d^2+v^2)+2*t^2*(d*(v-g)+v*(-d-2*k*v)) =
  2*t^2*(k*(d^2-v^2)-d*g) := by ring

theorem sudden (C U T : ℝ) :
   3*T*C*(4*U)^2=4*(4*C*U)*(3*U*T) := by ring

theorem cancellation (a b r : ℝ) :
   ((1+r)*a/2-(1-r)*a/2)^2+((1+r)*b/2-(1-r)*b/2)^2 =
   r^2*(a^2+b^2) := by ring

#print axioms frame
#print axioms energy
#print axioms normRate
#print axioms sudden
#print axioms cancellation
end Release

namespace Release
def formQ (j h x y : ℝ) := j*x^2 + y^2 + 3*h*x*y
theorem split (j h x y u v : ℝ) :
    formQ j h (x+u) (y+v) =
    formQ j h x y + formQ j h u v + 2*(j*x*u+y*v)+3*h*(x*v+y*u) := by
  unfold formQ
  ring

theorem square (j h x y : ℝ) :
    4*formQ j h x y = (2*y+3*h*x)^2+(4*j-9*h^2)*x^2 := by
  unfold formQ
  ring

#print axioms split
#print axioms square
end Release
