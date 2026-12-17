import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Odd
theorem det (x m s u : ℝ) :
    x*(x*(x-s))-m*(m*(x-s))-u*(x*u)=(x^2-m^2)*(x-s)-x*u^2 := by ring

theorem shift (m a b : ℝ) :
    (m+b)-(m-a)=a+b := by ring

theorem integrate (m d s u x : ℝ) (h : d*s=u^2) :
    (x^2-m^2)*(x-s)-x*u^2= -s*(x^2+d*x-m^2)+x*(x^2-m^2) := by
  linear_combination x*h

theorem light (a b d m : ℝ) (p : 0<a+b) (h : a^2+d*a=m^2) (k : b^2-d*b=m^2) :
    b-a=d := by
  apply mul_right_cancel₀ p.ne'
  linear_combination k-h

theorem recoil (x y z : ℝ) : (x+y)^2-4*x*y+z^2=(x-y)^2+z^2 := by ring

theorem threshold (e m u d v : ℝ) (h : (m*e+u*d)^2 ≤ 2*m*e*u^2*v^2)
    (p : 0<m*e*u) : 2*d ≤ u*v^2 := by
  apply le_of_mul_le_mul_left _ p
  nlinarith [sq_nonneg (m*e-u*d)]

theorem exchange (x y a b : ℝ) :
    (x*y-a)+(b-x*y)=b-a := by ring

end Odd
#print axioms Odd.det
#print axioms Odd.shift
#print axioms Odd.integrate
#print axioms Odd.light
#print axioms Odd.recoil
#print axioms Odd.threshold
#print axioms Odd.exchange
