import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Gate
theorem stress (e b z x v k u g p : ℝ) :
  2*e*(k*z*b+u*b)-2*x*v*e^2+2*x*v*b^2+2*z*b*(-k*e) +
  2*v*(x*(e^2-b^2-p)-g*v)+2*v*x*p+2*g*v^2=2*u*b*e := by ring
theorem drive (d b z k u : ℝ) :
  2*d*(k*z*b+u*b)*z-2*b*(-k*d)=
    2*d*b*(k*(z-1)^2+(u+2*k)*z) := by ring
theorem energy (y r b : ℝ) :
    (1-b)+b*(1+y)^2+r*y*(1+y)-(1+y) =
    y*((r+2*b-1)+(r+b)*y) := by ring
theorem onset (y r b : ℝ)
    (h : y*((r+2*b-1)+(r+b)*y) ≤ 0) :
    y*((r+b)*y) ≤ y*(1-r-2*b) := by linarith
theorem barrier (y : ℝ) :
  (1+1000*y)^2-(1+y)^2=999*y*(2+1001*y) := by ring
theorem ratio (y : ℝ) (h : 1/1000 ≤ y) :
   1000*(1+y) ≤ 501*(1+1000*y) := by linarith
theorem force (y d b r : ℝ) :
   d^2 - b^2*(1+y)^2-r = d^2-b^2-r-b^2*y*(2+y) := by ring
theorem integral (x v g h a : ℝ) (hg : 0 ≤ g)
    (s : x ≤ a) (t : v ≤ h) (q : h+g*a < 1) :
    v+g*x < 1 := by nlinarith
#print axioms stress
#print axioms drive
#print axioms energy
#print axioms onset
#print axioms barrier
#print axioms ratio
#print axioms force
#print axioms integral
end Gate
