import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Pair

theorem convex_release (D x y Ci Cf Fi Ff p n H : ℝ)
    (h : H ≤ D*(y-x) + Ci*Fi - Cf*Ff)
    (ha : D*y-Cf*Ff ≤ Cf*p)
    (hb : -D*x + Ci*Fi ≤ Ci*(2*D*n-p))
    (hc : Ci ≤ Cf) (hd : 0 ≤ 2*D*n-p) :
    H ≤ 2*Cf*D*n := by
  linarith [mul_le_mul_of_nonneg_right hc hd]

theorem finite_slots (D x y Ci Cf E H L : ℝ)
    (h : H ≤ D*(y-x)+E)
    (ha : y ≤ Cf) (hb : -Ci ≤ x) (hc : Ci ≤ Cf)
    (hd : 0 ≤ D) (he : E ≤ Ci*L) (hl : 0 ≤ L) :
    H ≤ Cf*(2*D+L) := by
  have ht : y-x ≤ 2*Cf := by linarith
  linarith [mul_le_mul_of_nonneg_left ht hd, mul_le_mul_of_nonneg_right hc hl]

theorem flux (e t z : ℝ) :
  (1+e)/2*(t-z) + (1-e)/2*(-t-z) = e*t-z ∧
  (1+e)/2*(t-z) - (1-e)/2*(-t-z) = t-e*z := by
  constructor <;> ring

theorem stationary (e t d w : ℝ) :
  (d-w)*(1+e)/2*(t-e*t) + (-d-w)*(1-e)/2*(-t-e*t)
  = d*t*(1-e^2) := by ring

theorem heating (d t e : ℝ) (hd : 0 < d*t) (he : e^2 < 1) :
    0 < d*t*(1-e^2) := mul_pos hd (sub_pos.mpr he)

theorem heat_fraction (e : ℝ) (a : -(1/100) ≤ e) (b : e ≤ 1/100) :
    9999/10000 ≤ 1-e^2 := by nlinarith

theorem odds (t z : ℝ) :
    (1+t)*(1-z) - (1-t)*(1+z) = 2*(t-z) := by ring

theorem cubic (x t : ℝ) (a : 0 ≤ t) (b : t ≤ x) : t^2 ≤ x^2 := by nlinarith

#print axioms convex_release
#print axioms finite_slots
#print axioms flux
#print axioms stationary
#print axioms heating
#print axioms heat_fraction
#print axioms odds
#print axioms cubic
end Pair
