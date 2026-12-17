import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Pulse
theorem kick (p a d r k g b v : ℝ) :
 a*r+p*(-g*r-(k^2+v+b*p)*d)-(-(v+b*p)*p-g*a)*d-a*r =
 -k^2*p*d-g*(p*r-a*d) := by ring
theorem variation (p f g d r : ℝ) :
 32*(p*r-f*d)=32*(p*r-(f-g*p)*d)-32*g*p*d := by ring
theorem continuity (p f g : ℝ) :
 32*p*(f-g*p)-32*f*p= -32*g*p^2 := by ring
theorem clock (p a t : ℝ) :
 p*(a*t)-a*(p*t)=0 := by ring
theorem rotation (x y a b : ℝ) (h : a^2+b^2=1) :
 (a*x-b*y)^2+(b*x+a*y)^2=x^2+y^2 := by
 linear_combination (x^2+y^2)*h
theorem symplectic (x y u v a b : ℝ) (h : a*b=1) :
 (a*x)*(b*v)-(a*y)*(b*u)=x*v-y*u := by
 linear_combination (x*v-y*u)*h
theorem angularLoss (g c s w : ℝ) (h : c^2+s^2=1) :
 2*c*(-s*w)+2*s*(c*w-g*s)= -2*g*(c^2+s^2)*s^2 := by
 linear_combination 2*g*s^2*h
theorem separatrix (t s y : ℝ) (h : t^2+s^2=1) (hh : y^4=2*s^2) :
 16*(-s*t/2)^2+(1-y^4)^2=1 := by
 rw [hh]
 linear_combination 4*s^2*h
theorem modeNorm (u : ℝ) :
 (-3*u)*((-3*u)+6*u^3)-(1-3*u^2)*(-(1-3*u^2)+3*u^2)=1 := by ring
theorem localContrast (loss delta : ℝ) (h : 0<loss) (hh : 7000*loss<delta) :
 1-loss+delta > 1 := by linarith
#print axioms kick
#print axioms variation
#print axioms continuity
#print axioms clock
#print axioms rotation
#print axioms symplectic
#print axioms angularLoss
#print axioms separatrix
#print axioms modeNorm
#print axioms localContrast
end Pulse
