import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Pressure

theorem matterTrace (a t c p r : ℝ) (h : t*c=r+p) :
    -4*a*p+a*t*c=a*(r-3*p) := by
  calc
    _ = -4*a*p+a*(t*c) := by ring
    _ = _ := by rw [h]; ring

theorem angularTrace (a f t b : ℝ) :
    (a-t*b)*f+3*a*f=(4*a-t*b)*f := by ring

theorem entropyForce (w s t u : ℝ) :
    w-s*t+t*s+u=w+u := by ring

theorem ensembleHessian (w c u v : ℝ) (h : c*v = -u) :
    c*(w-u*v)=c*w+u^2 := by
  calc
    _ = c*w-u*(c*v) := by ring
    _ = _ := by rw [h]; ring

theorem switch (t cosD y b q : ℝ)
    (l : t = y*cosD*q - b) :
    (t > 0 ↔ y*cosD*q > b) := by rw [l]; exact sub_pos

theorem intervalLoss (w x y z : ℝ) (h : w ≤ x) (j : 0 ≤ y)
    (k : z = x + y) : w ≤ z := by linarith

theorem stiffness (a b p : ℝ) :
    (a+b)*a*p^2 - (a*p)^2 = a*b*p^2 := by ring

theorem critical (a b p q : ℝ) (h : p = 0) (j : q = 0) :
    a*p^2+b*q=0 := by rw [h,j];ring

theorem sumRule (x y u q : ℝ) (h : x^2+y^2=1)
    (j : q*(1-u*(1-x)/2) = y^2) :
    x^2+q*(1-u*(1-x)/2)=1 := by rw [j,h]

theorem cold (p r x c : ℝ) (h : r*p = x) :
    (r*p)^2 + c^2 = x^2+c^2 := by rw [h]

theorem calibration (p x : ℝ) :
   (p*x)^4=p^4*x^4 := by ring

#print axioms matterTrace
#print axioms angularTrace
#print axioms entropyForce
#print axioms ensembleHessian
#print axioms switch
#print axioms intervalLoss
#print axioms stiffness
#print axioms critical
#print axioms sumRule
#print axioms cold
#print axioms calibration
end Pressure
