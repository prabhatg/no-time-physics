import Mathlib
namespace L402
theorem branch {B c y g : ℝ} (hc : 0 < c) (hb : B = c*(82*y-g)) :
    0 < B ↔ g/82 < y := by
  rw [hb, mul_pos_iff_of_pos_left hc]
  constructor <;> intro h <;> linarith

theorem split {T B X F D : ℝ}
    (ht : 54*T+18*B-17*X = 12*(F+D))
    (hb : 18*T+54*B-5*X = 12*F) : 3*(T-B) = X+D := by linarith

theorem anchor {g a : ℝ} (hg : 0 < g) (ha : 0 < a)
    (h : 1/g^2 < 1/a^2) : a < g := by
  have hh := (div_lt_div_iff₀ (sq_pos_of_pos hg) (sq_pos_of_pos ha)).mp h
  by_contra! h'
  nlinarith [mul_nonneg (sub_nonneg.mpr h') (add_nonneg ha.le hg.le)]

theorem mirrored {p u : ℝ} (hp : p = 1-u) : 1-p = u := by linarith
theorem sides {l r : ℝ} (h : l+r ≠ 0) : l/(l+r) + r/(l+r) = 1 := by
  rw [← add_div, div_self h]
theorem shift {x m d : ℝ} (h : x = m * Real.exp d) (hm : 0 < m) :
    Real.log (x/m) = d := by
  rw [h, mul_comm, mul_div_cancel_right₀ _ hm.ne', Real.log_exp]

#print axioms branch
#print axioms split
#print axioms anchor
#print axioms mirrored
#print axioms sides
#print axioms shift
end L402
