import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

import Mathlib.Tactic.LinearCombination
namespace Weak
noncomputable section
-- Factorial expansion of link noise and all shared blocking corrections.
theorem pairs (N : ℕ) (f : Fin N → ℝ) :
    (∑ i, f i)^2 = ∑ i, ∑ j, f i * f j := by
  rw [sq, Finset.sum_mul]
  simp_rw [Finset.mul_sum]

theorem phaseCancel {R : Type*} [Ring R] (x y y' z : R) (h : y*y'=1) :
    (x*y)*(y'*z) = x*z := by rw [mul_assoc, ← mul_assoc y, h, one_mul]
theorem iterate {R : Type*} [Ring R] (G D C : R)
    (h : D*G=1) (d : D=1-C) : G=1+C*G := by
  rw [d,sub_mul,one_mul] at h
  exact sub_eq_iff_eq_add.mp h

theorem inverseChange {R : Type*} [Ring R] (G D U T : R)
    (h : G*D=1) (k : T*U=1) : G-U=G*(T-D)*U := by
  rw [mul_sub, sub_mul, h, one_mul, mul_assoc, k, mul_one]

variable (s t u v w x y z a b c d e m p q r : ℝ)
theorem orderedPairs (h : x^2 = y+z) : x*(x-1)=y+z-x := by nlinarith
theorem covariance (h : x = m^2 - a + b) :
    m + x - m^2 = m-a+b := by linarith
theorem linkgate (hm : 0 < m) (ha : a ≤ 1/2)
    (hl : (1-a)*m ≤ x) (hv : v ≤ 70*m) :
    v / x^2 ≤ 280/m := by
  have hx : 0 < x := by nlinarith
  have h : m/2 ≤ x := by nlinarith
  rw [div_le_div_iff₀ (by positivity) hm]
  nlinarith [mul_self_le_mul_self (by positivity : 0 ≤ m/2) h,
    mul_le_mul_of_nonneg_right hv hm.le]

theorem variance (h : c=x) : v-2*c+x=v-x := by linarith
theorem coefficient : (1-t/6)*(3-t/2)=(t-6)^2/12 := by ring
theorem portZero (h : ∀ t : ℝ, 0 < t → 0 ≤ (1-x*t)*(6-t)) : x=1/6 := by
  have hx : 0 < x := by linarith [h 12 (by norm_num)]
  have ht : 0 < (6*x+1)/(2*x) := by positivity
  have e : ((1-x*((6*x+1)/(2*x)))*(6-(6*x+1)/(2*x)))*(4*x) = -(6*x-1)^2 := by
    field_simp
    ring
  have p := mul_nonneg (h _ ht) (show 0 ≤ 4*x by positivity)
  rw [e] at p
  nlinarith [sq_nonneg (6*x-1)]
-- Definite integral on monomials is encoded by the elementary power rule.
def integ (a : ℚ) (xs : List (ℕ × ℚ)) : ℚ :=
  (xs.map fun p => p.2 * a^(p.1+1) / (p.1+1)).sum
theorem bankIntegral :
    integ 1 [(2,1),(3,-2),(4,1)] *
    integ (1/2) [(1,1),(2,-3),(3,2)] = 1/960 := by norm_num [integ]
theorem noise (ha : 0 < a) (h : a*b ≤ 1) : b ≤ 1/a := by
  apply (le_div_iff₀ ha).mpr; linarith

theorem radial :
    (6-54*s+48*s^2-8*s^3)/6=1-9*s+8*s^2-4*s^3/3 := by ring
theorem angular :
    (2/3-4/3)*t/8+(2/3+4/3)*s/24=(s-t)/12 := by ring
theorem ratio (hd : 0 ≤ d) (hd' : d < 1) (ha : 0 < a)
    (h : (1-d)*a ≤ b) (g : b ≤ (1+d)*a) (ht : 0 ≤ t) :
    -d/(1-d) ≤ (a+t)/(b+t)-1 ∧ (a+t)/(b+t)-1 ≤ d/(1-d) := by
  have hp : 0 < 1-d := by linarith
  have hb : 0 < b+t := by nlinarith
  rw [div_sub_one hb.ne',div_le_div_iff₀ hp hb,div_le_div_iff₀ hb hp]
  have H : 0 ≤ d*t := mul_nonneg hd ht
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left h hd, mul_nonneg (sq_nonneg d) ha.le]
  · nlinarith
theorem sharedGram (hd : 0 < d) (hc : 0 < c) :
    (c*x + t*c*d)/(c*d) = x/d+t := by field_simp; ring
theorem schur (ha : a ≠ 0) (hx : a-x≠0) :
    (p*x/a^2)/(1-x/a)=p*(1/(a-x)-1/a) := by field_simp; ring
theorem energy : a^2 - 2*a*b + 6*y^2 = (a-b)^2 + 6*y^2-b^2 := by ring
theorem response (hp : 0 < p) (ha : 0 < a) (hx : x < a) :
    p^2*(1/(p*(a-x)))-p/a=p*(1/(a-x)-1/a) := by
  have hh : 0 < a-x := by linarith
  field_simp; ring
theorem dark : (1-(6:ℝ)/6)^2*y=0 := by ring
theorem darkAdmixture : (0+t*x)^2=t^2*x^2 := by ring
theorem determinant : (s+x)*(s+y)-a^2 = s^2+(x+y)*s+x*y-a^2 := by ring
theorem relativeTrace : (x^2+a^2)+(y^2+a^2)-(x^2+y^2)=2*a^2 := by ring
theorem charge (h : a ≠ 0) (g : x*a=a*y) : x=y := by
  exact mul_right_cancel₀ h (by rw [g,mul_comm])
theorem thermal (h : 0 ≤ t) (k : 0 ≤ y) (ha : y ≤ x) :
    0 ≤ t*y/3 ∧ t*y/3 ≤ t*x/3 := by
  constructor
  · positivity
  · nlinarith
theorem hidden (ha : 0 < a) : 6/(a+2)*(1+2/a)=6/a := by field_simp
theorem pole (h : x>0) (j : x < a) : 1/(a-x)>1/a := by
  exact one_div_lt_one_div_of_lt (by linarith) (by linarith)
#print axioms pairs
#print axioms phaseCancel
#print axioms iterate
#print axioms inverseChange
#print axioms orderedPairs
#print axioms covariance
#print axioms linkgate
#print axioms variance
#print axioms coefficient
#print axioms portZero
#print axioms bankIntegral
#print axioms noise
#print axioms radial
#print axioms angular
#print axioms ratio
#print axioms sharedGram
#print axioms schur
#print axioms energy
#print axioms response
#print axioms dark
#print axioms darkAdmixture
#print axioms determinant
#print axioms relativeTrace
#print axioms charge
#print axioms thermal
#print axioms hidden
#print axioms pole
end
end Weak
