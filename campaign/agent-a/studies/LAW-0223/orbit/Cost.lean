import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory
namespace Cost

-- In the square complement D₂ coordinates, N(r,s)=r²+s².
theorem shear (r s a b d j : ℤ) (h : d*j=r^2+s^2) :
    d*(j+2*a*r+2*b*s+d*(a^2+b^2))=(r+d*a)^2+(s+d*b)^2 := by
  linarith

theorem lift (r s d k : ℤ) (hk : 0<k) :
    (k*d ∣ (k*r)^2+(k*s)^2) ↔ d ∣ k*(r^2+s^2) := by
  rw [show (k*r)^2+(k*s)^2=k*(k*(r^2+s^2)) by ring]
  exact mul_dvd_mul_iff_left (ne_of_gt hk)

-- A primitive pair of product d. Divide by the square of the observed chord.
theorem factor (a c d m l N P R : ℝ)
    (ha : 0<a) (hc : 0<c) (hd : 0<d) (hm : 0<m) (hl : 0<l) :
    ((a/m)^2*(c/l)^2*(2*m*l/(a*c))*(N/d)*(P/m)*(R/l))/(2*d*m*l/(a*c))^2 =
    (a^3*c^3/2)*(N/d^3)*(P/m^4)*(R/l^4) := by
  field_simp
  ring

theorem probe (s : ℝ) (p : 0<s) :
    (∫ x in (s/2)..s, (1:ℝ)/x) = log 2 := by
  rw [integral_one_div_of_pos (by positivity) p,show s/(s/2)=2 by field_simp]

-- Exact maximum of y(1-y^4).
theorem extremum (x y : ℝ) (h : x^4=1/5) (p : 0≤x) (q : 0≤y) :
    y*(1-y^4)≤4*x/5 := by
  have e : 0 ≤ (y-x)^2*(y^3+2*x*y^2+3*x^2*y+4*x^3) := by positivity
  linarith [congrArg (fun t : ℝ => t*x) h,congrArg (fun t : ℝ => t*y) h]

theorem corner (a c T s D : ℝ) (ha : 0<a) (hc : 0<c) (hs : 0<s)
    (h : 2=s*T^2) (hd : 1≤D) (q : 2*D/(a*c) ≤ s) : T≤a ∨ T≤c := by
  by_contra! k
  rw [div_le_iff₀ (by positivity)] at q
  have g : a*c < T*T := (mul_lt_mul_of_pos_right k.1 hc).trans (mul_lt_mul_of_pos_left k.2 (ha.trans k.1))
  nlinarith [mul_lt_mul_of_pos_left g hs]

theorem split (W x Z s R y : ℝ)
    (p : 0<Z) (q : 0≤s) (k : 0≤x)
    (a : x^4=1/5) (b : 0≤y) (u : y≤1)
    (v : W≤y*Z+(1-y^2)*Z^2*s/2)
    (h : R≤W*(1-y^4)) :
    R ≤ Z*(4*x/5+Z*s/2) := by
  have hy : 0≤1-y^4 := sub_nonneg.mpr (pow_le_one₀ b u)
  have e := mul_le_mul_of_nonneg_right v hy
  have f : (1-y^2)*(1-y^4) ≤ 1 :=
    (mul_le_of_le_one_left hy (by nlinarith)).trans (by nlinarith [sq_nonneg (y^2)])
  linarith [mul_le_mul_of_nonneg_left (extremum x y a k b) p.le,
    mul_le_mul_of_nonneg_left f (show 0≤Z^2*s by positivity)]

variable {Ω : Type*} [MeasurableSpace Ω]

-- One deterministic rule, arbitrary dependence among the paths in a draw.
theorem noise (μ : Measure Ω) (V Y : Ω → ℝ) (a C : ℝ)
    (ha : 0<a) (hc : 0<C)
    (iv : Integrable (fun t => V t^2) μ) (iy : Integrable (fun t => Y t^2) μ)
    (im : Integrable (fun t => V t * Y t) μ)
    (hit : a ≤ ∫ t, V t * Y t ∂μ) (cap : (∫ t, Y t^2 ∂μ) ≤ C) :
    a^2/C ≤ ∫ t, V t^2 ∂μ := by
  have e := integral_mono (im.const_mul (2*C*a))
    ((iv.const_mul (C^2)).add (iy.const_mul (a^2)))
    (show ∀ t, 2*C*a*(V t*Y t) ≤ C^2*V t^2+a^2*Y t^2 from by
      intro t
      nlinarith [sq_nonneg (C*V t-a*Y t)])
  simp only [Pi.add_apply] at e
  rw [integral_const_mul,integral_add (iv.const_mul _) (iy.const_mul _),
    integral_const_mul,integral_const_mul] at e
  apply (div_le_iff₀ hc).mpr
  apply le_of_mul_le_mul_left _ hc
  linarith [mul_le_mul_of_nonneg_left hit (show 0≤2*C*a by positivity),
    mul_le_mul_of_nonneg_left cap (sq_nonneg a)]

#print axioms shear
#print axioms lift
#print axioms factor
#print axioms probe
#print axioms corner
#print axioms extremum
#print axioms split
#print axioms noise
end Cost

namespace Cost
-- Rearrangement on a finite height window. The endpoint R is the radius of
-- the filled interval with the same cubic moment. W(T) ≤ square root of Z(T).
theorem filled (w : ℝ → ℝ) (T R : ℝ) (pr : 0<R) (rt : R≤T)
    (lo : ∀ t, 0≤w t) (hi : ∀ t, w t≤1)
    (i : ∀ a b, IntervalIntegrable (fun t => t*w t) volume a b)
    (j : ∀ a b, IntervalIntegrable (fun t => t^3*w t) volume a b)
    (mass : (∫ t in (0:ℝ)..T, t^3*w t) = R^4/4) :
    (∫ t in (0:ℝ)..T, t*w t) ≤ R^2/2 := by
  let f := fun t => R^2*(t*w t) - t^3*w t
  have h (a b : ℝ) : IntervalIntegrable f volume a b := ((i a b).const_mul _).sub (j a b)
  have k : (∫ t in (0:ℝ)..R, f t) ≤ (∫ t in (0:ℝ)..R, R^2*t - t^3) := by
    apply intervalIntegral.integral_mono_on pr.le (h _ _)
      ((continuous_const.mul continuous_id').sub (continuous_id'.pow 3) |>.intervalIntegrable _ _)
    intro t ht
    have hh : 0≤R^2-t^2 := by nlinarith [ht.1,ht.2]
    unfold f
    nlinarith [mul_nonneg (mul_nonneg ht.1 hh) (sub_nonneg.mpr (hi t))]
  have u : (∫ t in R..T, f t) ≤ (∫ _ in R..T, (0:ℝ)) := by
    apply intervalIntegral.integral_mono_on rt (h _ _) intervalIntegrable_const
    intro t ht
    have hh : 0≤t^2-R^2 := by nlinarith [ht.1]
    unfold f
    nlinarith [mul_nonneg (mul_nonneg (pr.le.trans ht.1) hh) (lo t)]
  have e := add_le_add k u
  rw [intervalIntegral.integral_add_adjacent_intervals (h _ _) (h _ _),
      intervalIntegral.integral_sub ((continuous_const.mul continuous_id').intervalIntegrable _ _)
        ((continuous_id'.pow 3).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, integral_id, integral_pow,
      intervalIntegral.integral_const] at e
  unfold f at e
  rw [intervalIntegral.integral_sub ((i _ _).const_mul _) (j _ _),
      intervalIntegral.integral_const_mul,mass] at e
  norm_num at e
  apply le_of_mul_le_mul_left _ (show 0<R^2 by positivity)
  linarith

#print axioms filled
end Cost
