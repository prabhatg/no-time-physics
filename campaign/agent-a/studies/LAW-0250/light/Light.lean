import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Light
-- f_NL normalization from separate-universe e^(−λ ζ) = 1−λ z
theorem timing (l f : ℝ) (h : l ≠ 0) (he : -l*(3*f/5)+l^2/2=0) :
    f=5*l/6 := by
  apply mul_left_cancel₀ h
  linear_combination (-5/3)*he
-- (1−a) exp(−4ζ)+a(1+y)^2 exp(−3ζ) = 1
theorem linear (a r A : ℝ) (ha : a < 4) (hr : r*(4-a)=3*a)
   (h : -4*(1-a)*A+a*(2-3*A)=0) : A=2*r/3 := by
  apply mul_left_cancel₀ (show 4-a ≠ 0 by linarith)
  linear_combination -h - (2/3)*hr
theorem quadratic (a r B : ℝ) (ha : a < 4) (hr : r*(4-a)=3*a)
    (h : (1-a)*(-4*B+8*(2*r/3)^2)+a*(1-6*(2*r/3)-3*B+9*(2*r/3)^2/2)=0) :
    B=r/3-4*r^2/9-2*r^3/9 := by
  apply mul_left_cancel₀ (show 4-a ≠ 0 by linarith)
  linear_combination -h + (-1/3+4*r/3+2*r^2/9)*hr
theorem fnl (r f : ℝ) (h : (3/5)*f*(2*r/3)^2=r/3-4*r^2/9-2*r^3/9)
    (hr : r ≠ 0) : 4*r*f=5-(20/3)*r-(10/3)*r^2 := by
  apply mul_left_cancel₀ hr
  linear_combination 15*h
theorem compensated (b c z x y : ℝ) (h : b*x=-c*y) :
  b*(3*x*z)+c*(3*y*z)=0 := by linear_combination 3*z*h
theorem loss (x y : ℝ) (hy : 0 < y) (h : x*x ≤ y*y) : x ≤ y := by
  by_contra! hc
  nlinarith [mul_pos (sub_pos.mpr hc) (show 0 < x+y by linarith)]
theorem gate (s x g p : ℝ) (h : g^2*s^2 ≥ p^2) :
  g^2*x^2*s^2 ≥ p^2*x^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg x)]
theorem quartic (a b gate S : ℝ) (ha : 0 ≤ a) (hb : b*S ≤ 1)
    (hs : 0 ≤ S) (hg : 1 ≤ gate*S) (hc : gate^2 ≤ a*b) : 1 ≤ a*S := by
  have h : 1 ≤ gate^2*S^2 := by nlinarith [sq_nonneg (gate*S-1)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hc) (sq_nonneg S), mul_nonneg (mul_nonneg ha hs) (sub_nonneg.mpr hb)]
#print axioms quartic
#print axioms timing
#print axioms linear
#print axioms quadratic
#print axioms fnl
#print axioms compensated
#print axioms loss
#print axioms gate
end Light
