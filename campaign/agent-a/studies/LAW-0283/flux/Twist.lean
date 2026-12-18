import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Twist

theorem vector (a b e : ℝ) (he : e*e=1) : (e*a)*(e*b)=a*b := by
  calc
    _ = e*e*(a*b) := by ring
    _ = _ := by rw [he, one_mul]

theorem triangle (a b c s t u : ℝ) (h : s*t*u=1) :
    (s*a)*(t*b)*(u*c) = a*b*c := by
  calc
    _ = s*t*u*(a*b*c) := by ring
    _ = _ := by rw [h,one_mul]

theorem oddCoefficient (d : ℝ) (fixed : d= -d) : d=0 := by linarith

-- Degree four after division by a unit series with linear term a,
-- when the numerator starts at degree three b.
theorem cumulant (a b c d : ℝ) (q : d+a*b=c) :
    d=c-a*b := by linarith

theorem fit (u : ℝ) :
    144*u^3 + (3756+58384-155136)*u^4 = u^3*(144-92996*u) := by ring

#print axioms vector
#print axioms triangle
#print axioms oddCoefficient
#print axioms cumulant
#print axioms fit
end Twist
