import Mathlib
namespace L518
theorem half_dust (x r f : ℝ) (hx : 0 < x) (hr : 0 < r)
    (hs : r*r = 1+x*x) (hf : 2*f = 1+x-r) : 2*f < x := by
  have h1 : 1 < r := by
    by_contra! hn
    nlinarith [mul_nonneg (sub_nonneg.mpr hn) (add_nonneg hr.le (by norm_num : (0:ℝ) ≤ 1)), mul_pos hx hx]
  linarith

theorem deceleration (x f d : ℝ) (hx : 0 < x)
    (hf : 2*f < x) (hd : 0 ≤ d) : 0 < x - 2*f + 3*x*d := by
  nlinarith [mul_nonneg hx.le hd]

theorem metric_curvature (gap g h : ℝ) (hg : 0 < gap) (hm : 0 < g)
    (hh : h = -2*gap*g) : h < 0 := by
  rw [hh]
  nlinarith [mul_pos hg hm]

theorem relaxed_negative (a b h : ℝ) (ha : 0 < a) (hb : b ≠ 0)
    (hh : a*h = -(b*b)) : h < 0 := by
  by_contra! hn
  have hh' : 0 ≤ a*h := mul_nonneg ha.le hn
  have hs : 0 < b*b := by
    rcases lt_or_gt_of_ne hb with hn | hp
    · exact mul_pos_of_neg_of_neg hn hn
    · exact mul_pos hp hp
  linarith

theorem vacuum_floor (p p0 X0 : ℝ) (h0 : p0 = -X0)
    (hm : p0 ≤ p) : -p ≤ X0 := by linarith

theorem pressure_nonnegative (p p0 : ℝ) (h0 : p0 = 0)
    (hm : p0 ≤ p) : 0 ≤ p := by linarith

theorem derivative_bound (p B : ℝ) (h : B / 2 ≤ p) : B ≤ 2*p := by linarith

theorem field_control (k1 k2 : ℝ) (h1 : k1 ≠ 0) (h2 : k2 ≠ 0) :
    (k2/k1)*(k1/k2)=1 := by field_simp [h1,h2] <;> ring

end L518
#print axioms L518.half_dust
#print axioms L518.deceleration
#print axioms L518.metric_curvature
#print axioms L518.relaxed_negative
#print axioms L518.vacuum_floor
#print axioms L518.pressure_nonnegative
#print axioms L518.derivative_bound
#print axioms L518.field_control
