import Mathlib

namespace L492
variable (a b c d e f g j k p r t u v w x y : ℝ)

theorem passive (h : 0 < e) (h1 : j*e ≤ p) : j ≤ p/e :=
  (le_div_iff₀ h).mpr h1

theorem reflected (h : 2*p=c*f) : p=c*f/2 := by linarith

theorem opposing : (p+x)-x=p := by ring

theorem flow (hr : 0 ≤ j*b) (h : j*b ≤ r) (hk : r^2 ≤ k*p) :
    (j*b)^2 ≤ k*p := by nlinarith

theorem equalPower (h : a+b=p) :
    4*a*b ≤ p^2 := by rw [← h]; nlinarith [sq_nonneg (a-b)]

theorem splitMarks (h : j ≠ 0) (q : t ≠ 0) :
    (j*t)*(f/(j*t))=f := by field_simp

theorem disk (h : x^2+y^2 ≤ 1) :
    (j*(1-x))^2 + (j*y)^2 ≤ 2*j*(j*(1-x)) := by
  have h' := mul_le_mul_of_nonneg_left h (sq_nonneg j)
  nlinarith

theorem single (h : x^2+y^2=1) :
    (j*(1-x))^2 + (j*y)^2 = 2*j*(j*(1-x)) := by
  linear_combination j^2*h

theorem diskMix (hp : 0 ≤ p) (hq : p ≤ 1)
    (h : a^2+b^2 ≤ 1) (i : c^2+d^2 ≤ 1) :
    (p*a+(1-p)*c)^2+(p*b+(1-p)*d)^2 ≤ 1 := by
  have z : 0 ≤ p*(1-p)*((a-c)^2+(b-d)^2) :=
    mul_nonneg (mul_nonneg hp (sub_nonneg.mpr hq)) (by positivity)
  have u := mul_le_mul_of_nonneg_left h hp
  have v := mul_le_mul_of_nonneg_left i (sub_nonneg.mpr hq)
  linarith

theorem rateFloor (hp : 0 < g) (h : g^2+w^2 ≤ 2*j*g) :
    (g^2+w^2)/(2*g) ≤ j := by
  rw [div_le_iff₀ (by positivity)]
  linarith

theorem zeroLoss (h : g^2+w^2 ≤ 2*j*g) (hg : g=0) : w=0 := by
  subst g
  nlinarith [sq_nonneg w]

theorem weakFloor (h : g^2+w^2 ≤ 2*j*g)
    (hj : j ≤ k) (hp : 0 ≤ g) : w^2 ≤ 2*k*g := by
  nlinarith [mul_le_mul_of_nonneg_right hj hp, sq_nonneg g]

theorem responseBound (h : g^2+w^2 ≤ 2*j*g)
    (hp : 0 ≤ g) (hj : j ≤ k) (hc : g ≤ c) (ht : c ≤ k) :
    w^2 ≤ 2*k*c-c^2 := by
  have z := mul_le_mul_of_nonneg_right hj hp
  have v := mul_nonneg (sub_nonneg.mpr hc) (show 0 ≤ 2*k-c-g by linarith)
  linarith

theorem silent (h : 0 < j) (k : 0 ≤ r) :
    (j+r)*((j*x+r)/(j+r)-1)=j*(x-1) := by
  field_simp
  ring

theorem fraction (k : 0 < f) :
    (j*x)/f ≤ 1 ↔ j*x ≤ f := by rw [div_le_iff₀ k, one_mul]

theorem balanced : (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring

theorem angularCertificate (h : a^2+b^2=1) :
    0 ≤ 20 + 12*a - 2*b - 12*(2*a*b) - 18*(3*a^2*b-b^3) := by
  have aux : (3*(a^3-3*a*b^2)+(a^2-b^2)+b)^2 +
      (3*(3*a^2*b-b^3)+2*a*b-a-3)^2 =
      20 + 12*a - 2*b - 12*(2*a*b) - 18*(3*a^2*b-b^3) := by
    linear_combination (9*a^4+6*a^3+18*a^2*b^2+10*a^2+6*a*b^2-12*a*b+6*a+9*b^4+10*b^2-2*b+11)*h
  rw [← aux]
  positivity

theorem third (h : 0 ≤ 32*j+12*(-r)-2*r-12*(2*r)-18*w)
    (hc : 2*j ≤ 5*r) : 3*w ≤ 7*r := by linarith

theorem uncertain (h : 0 ≤ 32*j+12*a-2*b-12*c-18*d)
    (hc : 2*j ≤ 5*r+2*u) (h1 : 12*a-2*b ≤ -14*r+v)
    (h2 : 2*r-x ≤ c) (h3 : 3*r-y ≤ d) :
    12*r ≤ 32*u+v+12*x+18*y := by linarith

theorem gap (h : (a+3)^2+(b-5/3)^2 ≤ (2/3:ℝ)^2) : b ≤ 7/3 := by
  nlinarith [sq_nonneg (a+3)]

end L492
#print axioms L492.passive
#print axioms L492.reflected
#print axioms L492.opposing
#print axioms L492.flow
#print axioms L492.equalPower
#print axioms L492.splitMarks
#print axioms L492.disk
#print axioms L492.single
#print axioms L492.diskMix
#print axioms L492.rateFloor
#print axioms L492.zeroLoss
#print axioms L492.weakFloor
#print axioms L492.responseBound
#print axioms L492.silent
#print axioms L492.fraction
#print axioms L492.balanced
#print axioms L492.angularCertificate
#print axioms L492.third
#print axioms L492.uncertain
#print axioms L492.gap
