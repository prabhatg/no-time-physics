import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace Dipole
-- One transverse component. Combine with the identical result for the other.
theorem step (e x p t : ℝ) (h : e ≠ 0) :
    e * (x + t * p / e) = e*x + t*p := by field_simp; ring
theorem vertex (a b c d x p q r s t : ℝ) (h : a+b=c+d) (k : p+q=r+s) :
    a*x + b*x + t*p + t*q = c*x + d*x + t*r + t*s := by
  linear_combination x*h + t*k
theorem kick (g p j x y t : ℝ) :
    g*((x+t*(p+j))-x-((y+t*p)-y)) = g*t*j := by ring
theorem closed (g p j x t : ℝ) :
    g*((x+t*(p+j-j))-x-t*p) = 0 := by ring
theorem positive (s q w : ℝ) (hs : 0<s) (hq : 0<q) (hw : 0≤w) :
    w/(q+s) - w/s + q*w/s^2 = q^2*w/(s^2*(q+s)) ∧
      0 ≤ q^2*w/(s^2*(q+s)) := by
  constructor
  · field_simp; ring
  · exact div_nonneg (mul_nonneg (sq_nonneg q) hw) (by positivity)
theorem localShift (x y c q : ℝ) :
    (x+c*(4*q))-4*(y+c*q)+3=x-4*y+3 := by ring
#print axioms step
#print axioms vertex
#print axioms kick
#print axioms closed
#print axioms positive
#print axioms localShift
end Dipole
