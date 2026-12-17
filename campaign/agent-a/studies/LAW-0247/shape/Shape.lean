import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Shape
theorem tangent (f d p q : ℝ) (hp : 0<p)
    (h : d < 2*q*f - q^2*p) : p*d < f^2 := by
  nlinarith [mul_lt_mul_of_pos_left h hp, sq_nonneg (f-q*p)]

theorem quotient (f d p : ℝ) (h : p*d < f^2) :
    d*(3*p+f)-f*(3*f+d)<0 := by linarith

theorem heat (p f d : ℝ) (hp : 0<p) (hf : 0<f) (h : 0<4*f+d) :
    0 < 4*p+f ∧ 3*(4*p+f) < 4*(3*p+f)+3*f+d := by
  constructor <;> linarith

theorem control (a b c d t : ℝ) (ht : 0≤t) (hu : t≤1)
    (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d) :
    0 < a*(1-t)^3+3*b*t*(1-t)^2+3*c*t^2*(1-t)+d*t^3 := by
  have hu' : 0 ≤ 1-t := by linarith
  rcases eq_or_lt_of_le ht with ht0|ht0
  · rw [← ht0]
    simpa using ha
  have aa := mul_nonneg ha.le (pow_nonneg hu' 3)
  have bb := mul_nonneg (mul_nonneg hb.le ht) (sq_nonneg (1-t))
  have cc := mul_nonneg (mul_nonneg hc.le (sq_nonneg t)) hu'
  have dd := mul_pos hd (pow_pos ht0 3)
  linarith

#print axioms tangent
#print axioms quotient
#print axioms heat
#print axioms control
end Shape
