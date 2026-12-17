import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Sensor
theorem optimum (x y : ℝ) : 2*x*y ≤ x^2+y^2 := by nlinarith [sq_nonneg (x-y)]
theorem shot (x y : ℝ) (h : x=y) : x^2+y^2=2*x*y := by rw[h];ring
theorem diff (q a b c d z : ℝ) :
 (a+q+c)-c-2*((a+b+q*z+d)-d)+(a+2*b+q*z^2)=q*(1-z)^2 := by ring
theorem neutral (q r a b c d : ℝ) (h : a*b=1) (j : c*d=1) :
  q*a*(q*b)-r*c*(r*d)=(q-r)*(q+r) := by linear_combination q^2*h-r^2*j
theorem gain (q r a b : ℝ) :
 (q*a)*(q*b)*r^2=(r*a)*(r*b)*q^2 := by ring
theorem clock (x y t : ℝ) : (x*t)*y=(y*t)*x := by ring
theorem counts (x y z : ℝ) : (x-z)-2*(y-z)+(z-z)=x-2*y+z := by ring
theorem variance (w : ℝ) : 2*(w+4*w+w)=12*w := by ring
#print axioms optimum
#print axioms shot
#print axioms diff
#print axioms neutral
#print axioms gain
#print axioms clock
#print axioms counts
#print axioms variance
end Sensor
