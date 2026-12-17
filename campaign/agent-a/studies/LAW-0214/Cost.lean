import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Cost
noncomputable section
variable {Ω : Type*} [MeasurableSpace Ω]

-- Tangent to the order response with respect to squared length.
theorem expLower (x m a : ℝ) :
    Real.exp (-a*m) + (-a*Real.exp (-a*m))*(x-m) ≤ Real.exp (-a*x) := by
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (-a*x - -a*m))
    (Real.exp_pos (-a*m)).le
  rw [← Real.exp_add] at h
  ring_nf at h ⊢
  exact h

theorem average (μ : Measure Ω) [IsProbabilityMeasure μ] (f g : Ω → ℝ)
    (m y b : ℝ) (i : Integrable f μ) (j : Integrable g μ)
    (hm : (∫ x, f x ∂μ)=m) (tangent : ∀ x, y+b*(f x-m) ≤ g x) :
    y ≤ ∫ x, g x ∂μ := by
  have k : Integrable (fun x => b*(f x-m)) μ := (i.sub (integrable_const m)).const_mul b
  have h := integral_mono ((integrable_const y).add k) j tangent
  simp only [Pi.add_apply] at h
  rw [integral_add (integrable_const _) k, integral_const_mul, integral_sub i (integrable_const m), hm] at h
  simpa using h

theorem deficiency (x m r : ℝ) (hx : 0≤x) (hm : 0≤m) (hr : 0<r) :
    m^2/(r+m) + (m*(2*r+m)/(r+m)^2)*(x-m) ≤ x^2/(r+x) := by
  have h : 0 ≤ r^2*(x-m)^2 := by positivity
  rw [show m^2/(r+m)+(m*(2*r+m)/(r+m)^2)*(x-m) =
    (m^2*(r+m)+m*(2*r+m)*(x-m))/(r+m)^2 by field_simp; ring,
    div_le_div_iff₀ (by positivity) (by positivity)]
  linarith

theorem primitive (t T : ℝ) (ht : 0<t) (hT : 0<T) :
    (1/2)*(Real.log (T/6) - (t/3-1)) ≤
      Real.log (1+T/t) - (1/2)*Real.log (1+2*T/t) := by
  have h : T/(2*t) ≤ (1+T/t)^2/(1+2*T/t) := by
    have H := div_pos hT ht
    rw [show T/(2*t)=T/t/2 by ring, le_div_iff₀ (by positivity)]
    rw [show 2*T/t = 2*(T/t) by ring]
    generalize T/t = v at *
    nlinarith
  have j := Real.log_le_log (by positivity) h
  have k := Real.log_le_sub_one_of_pos (by positivity : 0<t/3)
  rw [Real.log_div (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_div (by positivity) (by positivity), Real.log_pow] at j
  rw [Real.log_div (by positivity) (by positivity)] at k ⊢
  rw [show (6:ℝ)=2*3 by norm_num, Real.log_mul (by positivity) (by positivity)]
  norm_num at j
  linarith

-- Integrated gap changes by at most delta*T^2 with correlated errors.
theorem cost (f g : ℝ → ℝ) (a b δ : ℝ) (ha : 0≤a) (hb : a≤b)
    (i : Continuous f) (j : Continuous g)
    (err : ∀ q, a≤q → q≤b → f q - g q ≤ δ) :
    (∫ q in a..b, q*f q) - (∫ q in a..b, q*g q) ≤ (b^2-a^2)/2*δ := by
  have u : Continuous (fun q => q*f q) := continuous_id.mul i
  have v : Continuous (fun q => q*g q) := continuous_id.mul j
  rw [← intervalIntegral.integral_sub (u.intervalIntegrable _ _) (v.intervalIntegrable _ _)]
  have aux : (∫ q in a..b, q*δ) = (b^2-a^2)/2*δ := by
    rw [intervalIntegral.integral_mul_const, integral_id]
  rw [← aux]
  apply intervalIntegral.integral_mono_on hb ((u.sub v).intervalIntegrable _ _)
    ((continuous_id.mul continuous_const).intervalIntegrable _ _)
  intro q hq
  have := mul_le_mul_of_nonneg_left (err q hq.1 hq.2) (ha.trans hq.1)
  simpa [mul_sub] using this

theorem change (A B C D T δ : ℝ) (lo : A-B≤T^2/2*δ)
    (hi : C-D≤((2*T)^2-T^2)/2*δ) :
    (C-B)/2 - (D-A)/2 ≤ δ*T^2 := by linarith

#print axioms average
#print axioms primitive
#print axioms cost
end
end Cost

namespace Cost
noncomputable section
-- Integrated target lower bound for the exact exponential moments.
theorem lower {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (t v : Ω → ℝ) (T : ℝ) (hT : 0<T) (ht : ∀ x, 0<t x)
    (i : Integrable (fun x => (t x)^2) μ) (j : Integrable (fun x => (t x)^3) μ)
    (k : Integrable v μ) (m2 : (∫ x, (t x)^2 ∂μ)=2) (m3 : (∫ x, (t x)^3 ∂μ)=6)
    (hv : ∀ x, v x = (t x)^2*(Real.log (1+T/t x) - 1/2*Real.log (1+2*T/t x))) :
    Real.log (T/6) ≤ ∫ x, v x ∂μ := by
  let a := (Real.log (T/6)+1)/2
  have h : ∀ x, a*(t x)^2 - (1/6)*(t x)^3 ≤ v x := by
    intro x
    rw [hv]
    unfold a
    linarith [mul_le_mul_of_nonneg_left (primitive (t x) T (ht x) hT) (sq_nonneg (t x))]
  have p := integral_mono ((i.const_mul a).sub (j.const_mul (1/6))) k h
  simp only [Pi.sub_apply] at p
  rw [integral_sub (i.const_mul a) (j.const_mul (1/6)), integral_const_mul, integral_const_mul, m2,m3] at p
  unfold a at p
  linarith

theorem clip {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (x y mask : Ω → ℝ) (ix : Integrable x μ) (iy : Integrable y μ)
    (im : Integrable mask μ) (h : ∀ i, |x i-y i| ≤ mask i) :
    |(∫ i, x i ∂μ) - (∫ i, y i ∂μ)| ≤ ∫ i, mask i ∂μ := by
  rw [← integral_sub ix iy, ← Real.norm_eq_abs]
  apply le_trans (norm_integral_le_integral_norm _)
  apply integral_mono (ix.sub iy).norm im
  intro i
  simpa [Real.norm_eq_abs] using h i
#print axioms lower
#print axioms clip
end
end Cost
