import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Energy
theorem injection (a b p q : ℝ) :
    ((a+p)^2+(b+q)^2-a^2-b^2)/2 =
    a*p+b*q+(p^2+q^2)/2 := by ring

theorem allocate (e q b : ℝ) (he : 0 ≤ e) (hq : 0 ≤ q)
    (hb : e+q ≤ b) : 4*e*q ≤ b^2 := by
  nlinarith [sq_nonneg (e-q)]

theorem projection (u v w x y z : ℝ) :
    (u*x+v*y+w*z)^2 ≤ (u^2+v^2+w^2)*(x^2+y^2+z^2) := by
  have h : (u^2+v^2+w^2)*(x^2+y^2+z^2)-(u*x+v*y+w*z)^2 =
      (u*y-v*x)^2+(u*z-w*x)^2+(v*z-w*y)^2 := by ring
  linarith [sq_nonneg (u*y-v*x),sq_nonneg (u*z-w*x),sq_nonneg (v*z-w*y)]
end Energy
#print axioms Energy.injection
#print axioms Energy.allocate
#print axioms Energy.projection
