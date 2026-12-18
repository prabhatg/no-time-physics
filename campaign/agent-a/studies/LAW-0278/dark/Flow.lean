import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Flow
theorem boost (e m p : ℝ) (hm : 0 < m) (he : 0 < e)
    (h : e^2=m^2+p^2) : m ≤ e ∧ 2*m*(e-m) ≤ p^2 ∧ p^2/e ≤ p^2/m := by
  have z : m ≤ e := by nlinarith
  refine ⟨z, by nlinarith [sq_nonneg (e-m)], ?_⟩
  exact div_le_div_of_nonneg_left (sq_nonneg p) hm z
theorem moment (x : ℝ) :
    4*x*(1-x^2)*((1-x^2)/2)^2=x*(1-x^2)^3 := by ring
theorem wBound (a e p : ℝ) (h : 8/15 ≤ e) (k : p ≤ 16/105*a^2) :
    p/e ≤ 2/7*a^2 := by
  rw [div_le_iff₀ (by linarith : 0<e)]
  nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg a)]
theorem scale (j t r q : ℝ) (h : q*r^2=j) :
    q*(r*t)^2=j*t^2 := by rw [← h]; ring
end Flow
#print axioms Flow.boost
#print axioms Flow.moment
#print axioms Flow.wBound
#print axioms Flow.scale
