import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic

namespace Witness

-- z = ψ − h, v = ψ', w = 1/Q. The norm is centered on the moving equilibrium.
theorem power (z v w : ℝ → ℝ) (x q dh dw : ℝ)
    (hz : HasDerivAt z (v x - dh) x)
    (hv : HasDerivAt v (-q*z x) x)
    (hw : HasDerivAt w dw x)
    (hc : w x * q = 1) :
    HasDerivAt (fun t => z t*z t + w t*(v t*v t))
      (-2*z x*dh + dw*v x^2) x := by
  have aux : (v x - dh)*z x + z x*(v x-dh) + (dw*(v x*v x) + w x*((-q*z x)*v x + v x*(-q*z x))) = -2*z x*dh + dw*v x^2 := by
    linear_combination -2*z x*v x*hc
  rw [←aux]
  exact (hz.mul hz).add (hw.mul (hv.mul hv))

-- Smooth radius sqrt(R²+ε²) is positive, so the derivative argument
-- also covers zeros of both solution components.
theorem rate (r dr z v w dw dh hd e : ℝ)
    (hp : 0 < r) (hr : r*r = z*z+w*(v*v)+e)
    (hw : 0 ≤ w) (he : 0 ≤ e) (h : 0 ≤ dw)
    (hh : dh*dh = hd*hd) (hk : 0 ≤ hd)
    (hc : 2*r*dr = -2*z*dh+dw*v^2) : -hd ≤ dr := by
  have ht : z*z ≤ r*r := by
    linarith [mul_nonneg hw (mul_self_nonneg (v))]
  have hv : z*dh ≤ r*hd := by
    have hx : (z*dh)^2 ≤ (r*hd)^2 := by
      rw [mul_pow, mul_pow, sq dh, hh]
      nlinarith [mul_le_mul_of_nonneg_right ht (mul_self_nonneg hd)]
    nlinarith [mul_nonneg hp.le hk]
  apply le_of_mul_le_mul_left _ hp
  linarith [mul_nonneg h (sq_nonneg v)]

-- Lower bound from an early positive impulse. D and B stand for
-- the massless extracted displacement and x times its derivative.
theorem impulse (x d b y a : ℝ)
    (hy : (1-x^2/5)*d ≤ y)
    (ha : b-2*x^2*d/5 ≤ a) :
    (3/4-11*x^2/20)*d+b ≤ 3*y/4+a := by linarith

-- A convex combination of three switch responses interpolates
-- the initial homogeneous vector.
theorem convex (a b c d e f u v r s : ℝ)
    (h : r=(1-u-v)*a+u*c+v*e) (k : s=(1-u-v)*b+u*d+v*f) :
    r-a = u*(c-a)+v*(e-a) ∧ s-b = u*(d-b)+v*(f-b) := by
  constructor <;> linarith

#print axioms power
#print axioms rate
#print axioms impulse
#print axioms convex
-- Scale the Bessel ODE of order ±1/4. w=x^(-1/4),
-- dw = -w/(4*x), ddw = 5*w/(16*x²).
theorem rescale (B U W D : ℝ → ℝ) (x q w : ℝ)
    (hx : x ≠ 0) (hw : W x = w)
    (hB : HasDerivAt B (U x) x)
    (hU : HasDerivAt U q x)
    (hW : HasDerivAt W (-w/(4*x)) x)
    (hD : D x = -w/(4*x)) (hDD : HasDerivAt D (5*w/(16*x^2)) x)
    (hQ : x^2*q + x*U x + (x^2-1/16)*B x = 0) :
    HasDerivAt (fun t => W t*B t) (w*U x-w/(4*x)*B x) x ∧
    HasDerivAt (fun t => D t*B t + W t*U t)
      (5*w/(16*x^2)*B x-2*(w/(4*x))*U x+w*q) x ∧
    x^2*(5*w/(16*x^2)*B x-2*(w/(4*x))*U x+w*q)
     + (3*x/2)*(w*U x-w/(4*x)*B x) + x^2*(w*B x)=0 := by
  constructor
  · have hz : -w/(4*x)*B x + W x*U x = w*U x-w/(4*x)*B x := by
      rw [hw]
      ring
    rw [← hz]
    exact hW.mul hB
  constructor
  · have hz : (5*w/(16*x^2)*B x + D x*U x) + (-w/(4*x)*U x + W x*q)
        = 5*w/(16*x^2)*B x-2*(w/(4*x))*U x+w*q := by
      rw [hD,hw]
      ring
    rw [←hz]
    exact (hDD.mul hB).add (hW.mul hU)
  · calc
      _ = w*(x^2*q + x*U x + (x^2-1/16)*B x) := by field_simp; ring
      _ = 0 := by rw [hQ,mul_zero]

-- Uniform exponential envelope for the exact tanh transform.
open Real
theorem envelope (z θ : ℝ) (hz : 1 ≤ z) (ht : θ < 1) :
    2*z*exp (-z)/(1-exp (-2*z)) ≤ 4/(1-θ)*exp (-θ*z) := by
  have hd : 1/2 ≤ 1-exp (-2*z) := by
    have hx := add_one_le_exp (2*z)
    rw [neg_mul, exp_neg]
    have h2 : 2 ≤ exp (2*z) := by linarith
    have hi : (exp (2*z))⁻¹ ≤ (2:ℝ)⁻¹ := by simpa only [one_div] using one_div_le_one_div_of_le (by norm_num : (0:ℝ) < 2) h2
    linarith
  have h := sub_pos.mpr ht
  have hz0 : 0 ≤ z := by linarith
  calc
    _ ≤ 4*z*exp (-z) := by
      apply (div_le_iff₀ (by linarith : 0 < 1-exp (-2*z))).2
      have hm := mul_le_mul_of_nonneg_left hd (mul_nonneg (show 0 ≤ 4*z by linarith) (exp_pos (-z)).le)
      linarith
    _ ≤ _ := by
      rw [div_mul_eq_mul_div]
      apply (le_div_iff₀ h).2
      have hg : (1-θ)*z ≤ exp ((1-θ)*z) := by linarith [add_one_le_exp ((1-θ)*z)]
      have hs := mul_le_mul_of_nonneg_right hg (exp_pos (-z)).le
      rw [← exp_add, show (1-θ)*z + -z = -θ*z by ring] at hs
      linarith

#print axioms rescale
#print axioms envelope
end Witness
