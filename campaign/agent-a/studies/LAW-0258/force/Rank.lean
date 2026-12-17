import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
namespace Rank

theorem cancel (a b x y c e : ℝ) :
  (a+b+c)-2*(a*x+b*y+c+e)+(a*x^2+b*y^2+c+2*e)
    = a*(1-x)^2+b*(1-y)^2 := by ring

theorem onePole (a z : ℝ) : a*(a*z^2) - (a*z)^2 = 0 := by ring
theorem pair (u v x y : ℝ) :
 (u+v)*(u*x^2+v*y^2)-(u*x+v*y)^2=u*v*(x-y)^2 := by ring

theorem positivePair (u v x y : ℝ) (hu : 0 < u) (hv : 0 < v) (h : y < x) :
 (u*x+v*y)^2 < (u+v)*(u*x^2+v*y^2) := by
  apply sub_pos.mp
  rw [pair]
  have hxy : 0 < x-y := sub_pos.mpr h
  positivity

theorem matchPair (u v x y z d : ℝ)
 (h : u+v=d) (k : u*x+v*y=d*z) :
 u*x^2+v*y^2-d*z^2=d*(x-z)*(z-y) := by
  linear_combination (x+y)*(k) - x*y*h

theorem spacingProduct (a b s t r q : ℝ)
 (hs : s*t=1) (hr : r*q=1) :
 (a*s+b*r)*(a*t+b*q)-(a+b)^2=a*b*(s*q+r*t-2) := by
  linear_combination a^2*hs + b^2*hr

theorem mirror (a s t : ℝ) (h : s*t=1) :
  (a*s)*(a*t)=a^2 := by linear_combination a^2*h

theorem differenceError (x y z r : ℝ)
 (a : -r ≤ x ∧ x ≤ r) (b : -r ≤ y ∧ y ≤ r) (c : -r ≤ z ∧ z ≤ r) :
 -4*r ≤ x-2*y+z ∧ x-2*y+z ≤ 4*r := by constructor <;> linarith

theorem determinantError (a b c x y z r : ℝ)
 (p : 0 ≤ a) (q : 0 ≤ b) (s : 0 ≤ c)
 (f : -r ≤ x ∧ x ≤ r) (g : -r ≤ y ∧ y ≤ r) (h : -r ≤ z ∧ z ≤ r) :
 a*c-b^2-r*(a+2*b+c)-2*r^2 ≤ (a+x)*(c+z)-(b+y)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr f.2) (sub_nonneg.mpr h.2),
    mul_nonneg (show 0 ≤ r+x by linarith) (show 0 ≤ r+z by linarith),
    mul_nonneg (sub_nonneg.mpr g.2) (show 0 ≤ r+y by linarith),
    mul_le_mul_of_nonneg_left h.1 p, mul_le_mul_of_nonneg_left g.2 q,
    mul_le_mul_of_nonneg_left f.1 s]

theorem countScale (a b c t k : ℝ) :
 (k*t*a)*(k*t*c)-(k*t*b)^2=(k*t)^2*(a*c-b^2) := by ring

theorem dilation (s d m : ℝ) : (s*m)*d=m*(s*d) := by ring

theorem jitter (a r x : ℝ) (h : -r ≤ x ∧ x ≤ r)
 (p : 0 ≤ a) : -a*r ≤ a*(1+x)-a ∧ a*(1+x)-a ≤ a*r := by
 constructor <;> nlinarith [mul_le_mul_of_nonneg_left h.1 p,mul_le_mul_of_nonneg_left h.2 p]
#print axioms cancel
#print axioms onePole
#print axioms pair
#print axioms positivePair
#print axioms matchPair
#print axioms spacingProduct
#print axioms mirror
#print axioms differenceError
#print axioms determinantError
#print axioms countScale
#print axioms dilation
#print axioms jitter
end Rank
