import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Readout

theorem divider (b e d : ℝ) :
    (b-e)^2 + 4*d^2 + 4*b*e = (b+e)^2+4*d^2 := by ring

theorem passive (b e d : ℝ) : 4*b*e ≤ (b+e)^2+4*d^2 := by
  nlinarith [sq_nonneg (b-e), sq_nonneg d]

theorem optimum (b x y d : ℝ) (h : x^2=b^2+4*d^2) :
    x*((y+b)^2+4*d^2) - y*((x+b)^2+4*d^2) = x*(x-y)^2 := by
  linear_combination (y-x) * h

theorem shared (a s n c : ℝ) :
    a*(s-c+(n+c))=a*(s+n) := by ring

theorem twoBand (a b s n t m : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hon : a*(s+n)=a*(t+m)) (hoff : b*n=b*m) : s=t := by
  linarith [mul_left_cancel₀ ha hon, mul_left_cancel₀ hb hoff]

theorem fisher (s j k : ℝ) (h : 0<j+k) :
    s^2*j - (s*j)^2/(j+k) = s^2*j*k/(j+k) := by
  have ne : j+k ≠ 0 := ne_of_gt h
  field_simp
  ring

theorem twoSlope (u v g h : ℝ) :
    (u+v)*(u*g^2+v*h^2)-(u*g+v*h)^2=u*v*(g-h)^2 := by ring

#print axioms divider
#print axioms passive
#print axioms optimum
#print axioms shared
#print axioms twoBand
#print axioms fisher
#print axioms twoSlope
end Readout
