import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real Filter Topology MeasureTheory
namespace Trace

theorem excess (n : ℕ) (hn : 3 ≤ n) : 4*n^2 < 4^n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n h ih =>
    rw [pow_succ 4 n]
    nlinarith

theorem ratio (n : ℕ) (hn : 4 ≤ n) :
    32 * 180 ≤ 7 * (2*n)*(2*n-1)*(2*n-2)*(2*n-3) := by
  calc
    _ ≤ 7*8*7*6*5 := by decide
    _ ≤ _ := Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul
      (Nat.mul_le_mul Nat.le.refl (by omega)) (by omega)) (by omega)) (by omega)

theorem traceTerm (b s h d : ℝ) (hs : 0 < s) :
    4 * (-(h-1+(b*s)^2/6)/s^3) - 2*b*(-(s*d+b*s^2/3)/s^3)
      = 2*((b*s)*d-2*h+2)/s^3 := by
  field_simp; ring

theorem quadratic (b E Ep c : ℝ) :
    4*(E+c*b^2)-2*b*(Ep+2*c*b) = 4*E-2*b*Ep := by ring

theorem density (x h d : ℝ) (hx : 0<x) :
    -( (-d*x^2-(1-h)*(2*x))/(x^2)^2 ) = (x*d-2*h+2)/x^3 := by
  field_simp; ring

theorem part (y a b : ℝ) (h : ℝ → ℝ) (hp : ℝ → ℝ)
    (hh : ∀ x ∈ Set.uIcc a b, HasDerivAt h (hp x) x)
    (hc : ContinuousOn h (Set.uIcc a b)) (hd : ContinuousOn hp (Set.uIcc a b)) :
    (∫ x in a..b, exp (-(y*x))*(-hp x)) =
    exp (-(y*a))*h a-exp (-(y*b))*h b-y*(∫ x in a..b, exp (-(y*x))*h x) := by
  have i : IntervalIntegrable (fun x => exp (-(y*x))*(-hp x)) volume a b :=
    (ContinuousOn.mul (by fun_prop) hd.neg).intervalIntegrable
  have j : IntervalIntegrable (fun x => y*(exp (-(y*x))*h x)) volume a b :=
    (ContinuousOn.mul continuousOn_const (ContinuousOn.mul (by fun_prop) hc)).intervalIntegrable
  have p : ∀ x ∈ Set.uIcc a b, HasDerivAt (fun x => -exp (-(y*x))*h x)
      (exp (-(y*x))*(-hp x) + y*(exp (-(y*x))*h x)) x := by
    intro x hx
    convert (((hasDerivAt_id' x).const_mul y).neg.exp.neg.mul (hh x hx)) using 1
    ring
  have t := intervalIntegral.integral_eq_sub_of_hasDerivAt p (i.add j)
  rw [intervalIntegral.integral_add i j, intervalIntegral.integral_const_mul] at t
  linarith

theorem probe (u r F : ℝ) (hu : 0 ≤ u) (hr : r < 1) :
    (1+u-r) * ((1+u-r)⁻¹ * F) = F := by
  have hp : 0 < 1+u-r := by linarith
  field_simp

theorem slope (t r a b l : ℝ)
    (h : t ≥ r → a-b ≤ -l*(t-r)) (k : t ≤ r → b-a ≤ -l*(r-t)) :
    (t-r)*(a-b) ≤ -l*(t-r)^2 := by
  rcases le_total r t with x|x
  · nlinarith [mul_le_mul_of_nonneg_left (h x) (sub_nonneg.mpr x)]
  · nlinarith [mul_le_mul_of_nonneg_left (k x) (sub_nonneg.mpr x)]

variable {Ω : Type*} [MeasurableSpace Ω]

theorem tilt (μ : Measure Ω) (t F : Ω → ℝ) (r c d : ℝ)
    (i : Integrable (fun x => t x-r) μ)
    (j : Integrable (fun x => (t x-r)*F x) μ)
    (k : Integrable (fun x => (t x-r)^2) μ)
    (cent : (∫ x, (t x-r) ∂μ) = 0)
    (p : ∀ x, (t x-r)*(F x-c) ≤ -d*(t x-r)^2) :
    (∫ x, (t x-r)*F x ∂μ) ≤ -d*(∫ x, (t x-r)^2 ∂μ) := by
  have h := integral_mono (j.sub (i.mul_const c)) (k.const_mul (-d))
    (show ∀ x, (t x-r)*F x-(t x-r)*c ≤ -d*(t x-r)^2 from by
      intro x; simpa [mul_sub] using p x)
  simpa only [Pi.sub_apply, integral_sub j (i.mul_const c), integral_mul_const,
    cent, zero_mul, sub_zero, integral_const_mul] using h

#print axioms excess
#print axioms ratio
#print axioms traceTerm
#print axioms quadratic
#print axioms density
#print axioms part
#print axioms probe
#print axioms slope
#print axioms tilt
end Trace
