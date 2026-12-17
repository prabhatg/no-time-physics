import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Edge
-- Polarization identities on the projective chart.
def norm (t x y z : ℝ) := t*t-x*x-y*y-z*z
theorem pairing (b c t x y z T X Y Z : ℝ) :
    b*(-c*norm T X Y Z/2)+c*(-b*norm t x y z/2)+
     (b*t*(c*T)-b*x*(c*X)-b*y*(c*Y)-b*z*(c*Z)) =
     -(b*c/2)*norm (T-t) (X-x) (Y-y) (Z-z) := by
  unfold norm
  ring

theorem trans (b c t x y z T X Y Z : ℝ) :
    2*b*(c-(t*T-x*X-y*Y-z*Z)-b*norm T X Y Z/2)+
    norm (t+b*T) (x+b*X) (y+b*Y) (z+b*Z) =
    2*b*c + norm t x y z := by
  unfold norm
  ring

-- One-step radial mass of the two windows.
theorem hard :
    (∫ b : ℝ in (1:ℝ)..2, (4/15)*b^2*(7/3)) = 196/135 := by
  rw [intervalIntegral.integral_mul_const, intervalIntegral.integral_const_mul,
    integral_pow]
  norm_num

theorem openChart :
    (∫ b : ℝ in (0:ℝ)..2, (b^3-b^4/2+b^5/12)) = 76/45 := by
  have h : ∀ n : ℕ, IntervalIntegrable (fun x : ℝ => x^n) volume 0 2 :=
    fun n => (continuous_id.pow n).intervalIntegrable _ _
  rw [intervalIntegral.integral_add ((h 3).sub ((h 4).div_const 2)) ((h 5).div_const 12),
      intervalIntegral.integral_sub (h 3) ((h 4).div_const 2),
      intervalIntegral.integral_div, intervalIntegral.integral_div, integral_pow, integral_pow,
      integral_pow]
  norm_num

-- Primitive collinear repeats from consecutive neighboring fractions.
theorem next (a b : ℝ) (n : ℕ) (_ha : 0<a) (hb : 0<b)
    (h : (n:ℝ)*a ≤ 2+b) (h' : 2+b < (n+1:ℝ)*a)
    (cap : a<2) :
    0 < n*a-b ∧ n*a-b ≤ 2 ∧ 2 < a+(n*a-b) ∧
    (n*a-b) / n < a := by
  have hn : 0<(n:ℝ) := by
    by_contra! he
    nlinarith
  refine ⟨by linarith, by linarith, by linarith, ?_⟩
  rw [div_lt_iff₀ hn]
  linarith
theorem block (a b : ℝ) (ha : 3/2<a) (ha' : a≤5/3)
    (hb : 3/2<b) (hb' : b≤5/3) :
    2*a≤2+b ∧ 2+b<3*a ∧ 2/3≤(2*a-b)/2 := by
  constructor <;> try linarith
  constructor <;> linarith
#print axioms pairing
#print axioms hard
#print axioms openChart
#print axioms next
end Edge
