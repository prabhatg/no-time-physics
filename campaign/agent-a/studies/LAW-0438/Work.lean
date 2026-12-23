import Mathlib
namespace L438

-- Dynamics after dividing energy fluxes by the common normalization.
theorem balance (p q dp v a t j : ℝ)
    (h : t^2/2*a + t*v + q = p + j) :
    p*dp + (p-q)*(dp-v) + t^2/2*v*a -
      (2*p-q)*dp + t*v^2 - j*v = 0 := by
  linear_combination v * h

theorem stringFlux (x y t : ℝ) :
    t*(x-y)^2 - (2*t*x)*(x-y) = t*y^2-t*x^2 := by ring

theorem passive (t v : ℝ) (h : 0 ≤ t) : 0 ≤ t*v^2 :=
  mul_nonneg h (sq_nonneg _)

theorem static (p q : ℝ) : p^2 ≤ p^2+(p-q)^2 := by
  linarith [sq_nonneg (p-q)]

-- D=(1+z²)/2. Multiplication by 2D−1 in the reduced response.
theorem response (z : ℂ) :
    (2*((1+z^2)/2)-1)*(1+z^2) = 2*z^2*((1+z^2)/2) := by ring

theorem lossNumerator (x : ℝ) :
    (1-x^2/2)*(2*x) - x*(1-x^2) = x := by ring

theorem lossDenominator (x : ℝ) :
    (1-x^2)^2 + (2*x)^2 = (1+x^2)^2 := by ring

theorem lossBound (x : ℝ) (h : 0 ≤ x) :
    x/(1+x^2)^2 ≤ x := by
  rw [div_le_iff₀ (by positivity : (0:ℝ) < (1+x^2)^2)]
  have hx : 1 ≤ (1+x^2)^2 := by nlinarith [sq_nonneg x, sq_nonneg (x^2)]
  simpa using mul_le_mul_of_nonneg_left hx h

theorem uniqueLag (t f h a b : ℝ) (ht : 0 < t)
    (ha : 2*t*a = f*h) (hb : 2*t*b = f*h) : a = b := by
  exact mul_left_cancel₀ (by positivity : (2:ℝ)*t ≠ 0) (ha.trans hb.symm)

theorem traceProjection (x y z : ℝ) (h : x^2+y^2+z^2 = 1) (r : ℝ) :
    r*x^2 + r*y^2 + r*z^2 = r := by linear_combination r*h

theorem dragPower (g u v : ℝ) (hg : 0 ≤ g) :
    -g*(u+v)^2 ≤ 0 := by
  exact mul_nonpos_of_nonpos_of_nonneg (by linarith) (sq_nonneg _)

theorem cut (s : ℝ) : s/25 > 2 ↔ s > 50 := by constructor <;> intro h <;> linarith

end L438
#print axioms L438.balance
#print axioms L438.stringFlux
#print axioms L438.passive
#print axioms L438.static
#print axioms L438.response
#print axioms L438.lossNumerator
#print axioms L438.lossDenominator
#print axioms L438.lossBound
#print axioms L438.uniqueLag
#print axioms L438.traceProjection
#print axioms L438.dragPower
#print axioms L438.cut
