import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Line
theorem dual (u b e : ℝ) : (e+u*b)-u*b=e := by ring
theorem flow (u d b v l r i : ℝ) :
  (d-u*b)*(l-u*r-v*b-i) + b*r =
  (d-u*b)*l+(b-u*(d-u*b))*r-v*(d-u*b)*b-i*(d-u*b) := by ring
theorem reciprocal (p y c e b g : ℝ) :
  32*p*(g+y^3*(1-y^4)/4+c*y^3*e*b)-8*(1-y^4)*y^3*p-
  32*c*y^3*p*e*b=32*p*g := by ring
theorem edge (a b p q : ℝ) :
  (a-b)*(p-q)+p*(b-a)+q*(a-b)=0 := by ring
theorem curlPair (x y X Y a b A B : ℝ) :
 x*(-B)+y*A+X*b-Y*a = a*(-Y)+b*X+A*y-B*x := by ring
theorem mirror (u e b : ℝ) : e+(-u)*(-b)=e+u*b := by ring
theorem dotNorm (x y a b : ℝ) :
  4*(x*a+y*b)^2 ≤ (x^2+y^2+a^2+b^2)^2 := by
  nlinarith [sq_nonneg (x^2+y^2-a^2-b^2),sq_nonneg (x*b-y*a)]
theorem weighted (x p w : ℝ) : 2*w*x*p≤p^2+w^2*x^2 := by
  nlinarith [sq_nonneg (p-w*x)]
theorem weightedNeg (x p w : ℝ) : -(2*w*x*p)≤p^2+w^2*x^2 := by
  nlinarith [sq_nonneg (p+w*x)]
theorem relative (d p w f a : ℝ) :
  2*p*(f*d+a)+2*w^2*d*p=2*(f+w^2)*d*p+2*p*a := by ring
theorem integrated (x g b : ℝ) (hg : g≤x) (h : 0≤b) : b*g≤b*x :=
  mul_le_mul_of_nonneg_left hg h
theorem combine (a b : ℝ) (ha : 0≤a) (hb : 0≤b) :
  a^2+b^2≤(a+b)^2 := by nlinarith [mul_nonneg ha hb]
#print axioms dual
#print axioms flow
#print axioms reciprocal
#print axioms edge
#print axioms curlPair
#print axioms mirror
#print axioms dotNorm
#print axioms weighted
#print axioms weightedNeg
#print axioms relative
#print axioms integrated
#print axioms combine
end Line
