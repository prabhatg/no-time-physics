import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Window

theorem step (x z p : ℝ) (hx : 0 < x) (hz : 0 < z) (hp : 0 < p) :
    1/(x*p) - 1/(p*(x+z)) = z/(x*p*(x+z)) := by
  field_simp
  ring

theorem productStep (P Q k z s : ℝ) (hP : 0 ≤ P) (h : P ≤ Q)
    (hk : 0 ≤ k) (hz : 0 ≤ z) (hs : s ≤ z) :
    P*(k*z+s) ≤ Q*((k+1)*z) := by
  have a : 0 ≤ (k+1)*z := by positivity
  nlinarith [mul_le_mul_of_nonneg_right h a, mul_le_mul_of_nonneg_left hs hP]

theorem massWindow (W Q f m : ℝ) (hp : 0 < W) (hq : 0 < Q)
    (h : Q*f ≥ m) (hm : 0 < m) (a : Q ≤ W) : m/W ≤ f := by
  have hf : 0 ≤ f := by
    by_contra! hf
    linarith [mul_neg_of_pos_of_neg hq hf]
  rw [div_le_iff₀ hp]
  nlinarith [mul_le_mul_of_nonneg_right a hf]

theorem twoPoles (z : ℝ) (h : 0 ≤ z) :
    1/(z+1)-1/(z+4) = 3/((z+1)*(z+4)) := by
  field_simp
  ring

theorem markNoise (mu e2 : ℝ) (h : 0 ≤ e2-mu^2) (rho : ℝ) (hr : 0 < rho) :
    (rho*mu)^2/rho ≤ rho*e2 := by
  rw [div_le_iff₀ hr]
  nlinarith [mul_nonneg (sq_nonneg rho) h]

end Window
#print axioms Window.step
#print axioms Window.productStep
#print axioms Window.massWindow
#print axioms Window.twoPoles
#print axioms Window.markNoise
