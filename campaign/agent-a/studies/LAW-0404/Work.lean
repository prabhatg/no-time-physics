import Mathlib

namespace L404

theorem increment (t : ℝ) (h : 1 + 3*t = 2) :
    81 * (3*t^2*(1-t)^2*(1-2*t)) = 4 := by
  have ht : t = 1/3 := by linarith
  rw [ht]
  norm_num

theorem expansion (z Ω : ℝ) (hz : 0 ≤ z) (h : 0 ≤ Ω) (h' : Ω ≤ 1) :
    1 ≤ 1 + Ω*((1+z)^3-1) ∧ 1 + Ω*((1+z)^3-1) ≤ (1+z)^3 := by
  have u : 0 ≤ (1+z)^3-1 := by
    nlinarith [sq_nonneg z, show 0 ≤ z^3 by positivity]
  constructor
  · linarith [mul_nonneg h u]
  · nlinarith [mul_nonneg (sub_nonneg.mpr h') u]

theorem fixedLambda (E L : ℝ) (h : E ≠ 0) :
    E^2 * (L/E^2) = L := by
  field_simp

theorem pressure (p x : ℝ) (hp : 0 ≤ p) (hl : p ≤ 1) (hx : 0 < x) :
    0 < 1-p+p*x := by
  rcases lt_or_eq_of_le hl with a | a
  · exact add_pos_of_pos_of_nonneg (sub_pos.mpr a) (mul_nonneg hp hx.le)
  · rw [a]
    simpa using hx

end L404

#print axioms L404.increment
#print axioms L404.expansion
#print axioms L404.fixedLambda
#print axioms L404.pressure
