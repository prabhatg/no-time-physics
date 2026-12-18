import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
namespace Background
theorem kinetic (x y m : ℝ) (hx : 0 ≤ x) (hm : 0 ≤ m) (h : m*x ≤ 6*y) :
    m^2*x^2 ≤ 36*y^2 := by
  have h₁ := mul_nonneg hm hx
  have h₂ := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 6*y + m*x by linarith)
  nlinarith
theorem balanced_floor (t d f w : ℝ) (h : d*w ≤ 36*f) (ht : t = w + 2*f) :
    d*t ≤ (36+2*d)*f := by
  rw [ht]
  linarith
theorem early_bound (t d f c : ℝ) (hd : 0 ≤ d) (hc : f ≤ c)
    (h : d*t ≤ (36+2*d)*f) : d*(t-2*c) ≤ 36*c := by
  nlinarith
end Background
#print axioms Background.kinetic
#print axioms Background.balanced_floor
#print axioms Background.early_bound
