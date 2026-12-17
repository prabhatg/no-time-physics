import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Burst

theorem energy (x : ℝ) :
    (1-x^4)^2 + (4*x^4-2*x^8)/2=1 := by ring

theorem trapping (x e : ℝ) (h : (1-x^4)^2≤e) (he : e<1) : x ≠ 0 := by
  intro q
  subst x
  norm_num at h
  linarith

theorem norm (a b c d : ℝ) (h : c^2+d^2=1) :
    (a*c-b*d)^2+(b*c+a*d)^2=a^2+b^2 := by
  linear_combination (a^2+b^2)*h

theorem coherent (a b c d : ℝ) :
    (a*d-b*c)^2+(a*c+b*d)^2=(a^2+b^2)*(c^2+d^2) := by ring

theorem fermion (p : ℝ) : 4*p*(1-p) ≤ 1 := by
  nlinarith [sq_nonneg (1-2*p)]

theorem variation (a b c d : ℝ) (ha : 0 ≤ a) (hb : a≤b) (hc : d≤c)
    (hd : d≤1) : |b*d-a*c| ≤ 2*(b-a) + a*c-b*d := by
  have p := mul_nonneg ha (sub_nonneg.mpr hc)
  have q := mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr hd)
  have hv : b*d-a*c ≤ b-a := by nlinarith
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem sum (a b c d e f : ℝ) (h : a+b+c≤d) (k : c+e+f≤b) :
    a+2*c+e+f ≤ d := by linarith

theorem determinant (b m d : ℝ) :
    (b^2+d^2)*m^2-(d*m)^2=b^2*m^2 := by ring

theorem ratio (a b p : ℝ) : a>p*(a+b) ↔ (1-p)*a>p*b := by
  constructor <;> intro h <;> linarith

#print axioms energy
#print axioms trapping
#print axioms norm
#print axioms coherent
#print axioms fermion
#print axioms variation
#print axioms sum
#print axioms determinant
#print axioms ratio
end Burst
