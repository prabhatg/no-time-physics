import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Rival

theorem transfer (p v e F y f h : ℝ) :
  p*(-3*h*p - 2*(F-e*(y-F))*f) + 2*F*f*p +
  2*e*((y-F)*(v-f*p) + v*(-3*h*v-y+F)) =
    -3*h*(p^2+2*e*v^2) := by ring

theorem minimum (e F y : ℝ) :
  (1+e)*(F^2+e*(y-F)^2) = ((1+e)*F-e*y)^2+e*y^2 := by ring

theorem mixing (a b d : ℝ) :
  (a+b*d^2)*b-(-b*d)^2=a*b := by ring

theorem actionDerivative (x v h k : ℝ) :
  3*h*(x^2+v^2+3*h*x*v)+2*x*v+2*v*(-x-3*h*v)
    + 3*k*x*v+3*h*(v^2+x*(-x-3*h*v)) = 3*k*x*v := by ring

theorem normFloor (x v h : ℝ) (a : 0 ≤ h) :
  (1-3*h/2)*(x^2+v^2) ≤ x^2+v^2+3*h*x*v := by
  nlinarith [mul_nonneg a (sq_nonneg (x+v))]

theorem productBound (x v : ℝ) :
    2*x*v ≤ x^2+v^2 ∧ -(x^2+v^2) ≤ 2*x*v := by
  constructor <;> nlinarith [sq_nonneg (x-v),sq_nonneg (x+v)]

theorem derivativeUpper (w u v h d : ℝ) (a : w=(1-3*h/2)*u)
    (b : 0 ≤ d) (c : -2*v ≤ u) :
  (1-3*h/2)*(-3*d*v) ≤ (3*d/2)*w ∨ 2 ≤ 3*h := by
  by_cases he : 3*h ≤ 2
  · left
    rw [a]
    nlinarith only [mul_nonneg (mul_nonneg (show 0 ≤ 1-3*h/2 by linarith) b)
      (show 0 ≤ u+2*v by linarith)]
  · right; linarith

theorem undamped (x v h : ℝ) :
  2*x*v+2*v*(-x-3*h*v)+3*h*(v^2+x*(-x-3*h*v)) =
    -3*h*(x^2+v^2+3*h*x*v) := by ring

theorem regulator (a b C J : ℝ) :
    C*(16*a^2+4*b) + J*(16*a^2+4*b) = (C+J)*(16*a^2+4*b) := by ring

theorem residual (a b C J : ℝ) (h : C + J = 0) :
   (16*a^2+4*b)*C = -(16*a^2+4*b)*J := by rw [show C = -J by linarith]; ring

theorem blind (a b x y : ℝ) :
  (a*x+b*y)^2+(a*y-b*x)^2=(a^2+b^2)*(x^2+y^2) := by ring

theorem rangeAlias (u v k : ℝ) (a : v*k=1) : (u*v)*k=u := by
  rw [mul_assoc, a, mul_one]

#print axioms transfer
#print axioms minimum
#print axioms mixing
#print axioms actionDerivative
#print axioms normFloor
#print axioms productBound
#print axioms derivativeUpper
#print axioms undamped
#print axioms regulator
#print axioms residual
#print axioms blind
#print axioms rangeAlias
end Rival
