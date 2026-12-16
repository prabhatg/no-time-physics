import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Connection
-- Elimination before and after adding a source, weighted Maxwell star.
theorem projected (x q c : ℝ) (hx : 0 < x) (hq : 0 < q) :
    (1-c*q*x)^2/(q*x) + c*(1-c*q*x) = 1/(q*x)-c := by
  field_simp
  ring
theorem positiveMass (M : ℝ) (h : 0 < M) (x y : ℝ) :
    0 ≤ M*(x-y)^2 := by positivity
theorem averageIdentity (α : Type) [MeasurableSpace α] (μ : Measure α) [IsProbabilityMeasure μ]
    (t : α → ℝ) (h : Integrable t μ)
    (Q : ℝ) (pos : ∀ i, 0 < Q + t i)
    (hk : Integrable (fun i => t i/(Q+t i)) μ) :
    (∫ i, (t i)^2/(Q+t i) ∂μ) =
    (∫ i, t i ∂μ) - Q*(∫ i, t i/(Q+t i) ∂μ) := by
  rw [← integral_const_mul, ← integral_sub h (hk.const_mul Q)]
  apply integral_congr_ae
  filter_upwards with i
  have hh := pos i
  field_simp
  ring
theorem noShared (u v k : ℝ) (h : 101*u < 99*v)
    (a : 100*k ≤ 101*u) (b : 99*v ≤ 100*k) : False := by linarith
theorem passive (Q C X : ℝ) (p : 0<Q) (h : 0<X)
    (dom : X*(1+Q*C) ≤ 1) : 1/Q ≤ 1/(Q*X)-C := by
  rw [le_sub_iff_add_le]
  have he : 1/Q+C=(1+Q*C)/Q := by field_simp; ring
  rw [he,div_le_div_iff₀ p (mul_pos p h)]
  nlinarith only [mul_le_mul_of_nonneg_left dom p.le]
theorem residual (d c l : ℝ) (hc : 0<c) :
    d+l^2*c=d ↔ l=0 := by
  constructor
  · intro e
    by_contra h
    have := mul_pos (sq_pos_of_ne_zero h) hc
    linarith
  · intro e
    simp [e]
#print axioms projected
#print axioms averageIdentity
#print axioms residual
#print axioms passive
#print axioms noShared
end Connection
