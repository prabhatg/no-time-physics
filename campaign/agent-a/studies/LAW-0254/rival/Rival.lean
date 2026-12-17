import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Rival
theorem smooth (t : ℝ) :
  1-t^3*(10-15*t+6*t^2)=(1-t)^3*(1+3*t+6*t^2) := by ring
theorem force (y : ℝ) :
  8*y^3*(y^4-1)=32*y^3*((y^4-1)/4) := by ring
theorem curvature (y : ℝ) :
  (7*y^6-3*y^2)*y^3+y^3*(1-y^4)*(3*y^2) = 4*(y^3)^3 := by ring
theorem weight (y s sp : ℝ) :
  3*(1-s+s*y^3)-y*(sp*(y^3-1)+3*y^2*s)=3*(1-s)+y*(1-y^3)*sp := by ring
theorem stability (u p k : ℝ) :
  2*p*(-(1+k^2)*u)+2*(1+k^2)*u*p=0 := by ring
theorem wronskian (a b c d m : ℝ) :
  c*d+a*(-m*b)-d*c-b*(-m*a)=0 := by ring
theorem derivative_pair (a b c d : ℝ) (h : a*d-b*c=1) :
  c*(a*b)+d*(-a^2) = -a ∧ c*b^2+d*(-a*b) = -b := by
  constructor
  · linear_combination -a*h
  · linear_combination -b*h
theorem shear (D a b : ℝ) :
  (a*b+(-D)*(-a^2))+(-a*b)=D*a^2 := by ring
theorem rank_one (a b : ℝ) :
  (a*b)^2+(b^2)^2+(-a^2)^2+(-a*b)^2=(a^2+b^2)^2 := by ring
theorem instability (k s err : ℝ) (hk : 0<k) (hs : 0<s)
    (he : err ≤ k*s/2) : 2 < 2+k*s-err := by
  nlinarith [mul_pos hk hs]
theorem pressure (e J P Pe Je : ℝ) (h : J+e*Je=P/2) :
  2*J+2*e*Je-P-e*Pe = -e*Pe := by linarith
theorem impulse (v D A k V : ℝ) :
  A*D + v*(-(V+k^2)*D) - (-V*v)*D-A*D = -k^2*v*D := by ring
#print axioms smooth
#print axioms force
#print axioms curvature
#print axioms weight
#print axioms stability
#print axioms wronskian
#print axioms derivative_pair
#print axioms shear
#print axioms rank_one
#print axioms instability
#print axioms pressure
#print axioms impulse
end Rival
