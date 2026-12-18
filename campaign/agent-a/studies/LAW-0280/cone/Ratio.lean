import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
namespace Cone
/-- d = (v_g - v_EM)/v_EM and e = v_EM/v_g − 1. -/
theorem sign (d e : ℝ) (hp : 0 ≤ e) (hr : d * (1+e) = -e) : d ≤ 0 := by
  by_contra! h
  nlinarith [mul_nonneg (le_of_lt h) hp]
theorem limit (d e u : ℝ) (hp : 0 ≤ e) (hr : d * (1+e) = -e) :
    -u ≤ d ↔ e * (1-u) ≤ u := by
  constructor
  · intro h
    nlinarith [mul_le_mul_of_nonneg_right h hp]
  · intro h
    by_contra! ht
    nlinarith [mul_le_mul_of_nonneg_right (le_of_lt ht) hp]
theorem budget (e d w : ℝ) (he : 0 ≤ e) (hr : d * (1+e) = -e)
    (h0 : w * e = 2941929 / 10000000) (h1 : w ≤ 189^4) :
    d < -(3 / 10^15) := by
  by_contra! h
  have h2 := (limit d e (3 / 10^15) he hr).mp h
  linarith [mul_le_mul_of_nonneg_right h1 he]
/-- A common renormalization of axes cancels from the ratio of squared speeds. -/
theorem axes (b e h t r u : ℝ) (hb : b = r * e) (hh : h = r * t)
    (hu : u * (e*h) = b*t) (hne : e*h ≠ 0) : u = 1 := by
  apply mul_right_cancel₀ hne
  rw [hu, one_mul, hb, hh, mul_assoc, mul_left_comm r e t]
end Cone
#print axioms Cone.sign
#print axioms Cone.limit
#print axioms Cone.budget
#print axioms Cone.axes
