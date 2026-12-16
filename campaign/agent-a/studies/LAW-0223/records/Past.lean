import Mathlib.Analysis.Analytic.Uniqueness
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Real

namespace Past

theorem estimate (m n : ℝ) (hm : 0<m) (hn : 0≤n) :
    (√n - √m)^2 ≤ (n-m)^2/m := by
  have h : n-m = (√n-√m)*(√n+√m) := by nlinarith [sq_sqrt hn, sq_sqrt hm.le]
  have e : m ≤ (√n+√m)^2 := by
    nlinarith [sq_sqrt hn,sq_sqrt hm.le,mul_nonneg (sqrt_nonneg n) (sqrt_nonneg m)]
  rw [le_div_iff₀ hm,h,mul_pow]
  exact mul_le_mul_of_nonneg_left e (sq_nonneg _)

theorem extrapolate (x y z : ℝ) :
    (4*x-3*y+12*z)^2 ≤ 19*(4*x^2+3*y^2+12*z^2) := by
  nlinarith [sq_nonneg (x+y),sq_nonneg (x-z),sq_nonneg (y+z)]

theorem root_error (a b u : ℝ) (ha : 0<a) (hb : a ≤ b) (hu : a ≤ u) :
    |1/b^2-1/u^2| ≤ 2*|u-b|/a^3 := by
  have p := ha.trans_le hb
  have q := ha.trans_le hu
  have r : a^3 ≤ u^2*b := by
    rw [pow_succ]
    exact mul_le_mul (pow_le_pow_left₀ ha.le hu 2) hb ha.le (sq_nonneg _)
  have s : a^3 ≤ b^2*u := by
    rw [pow_succ]
    exact mul_le_mul (pow_le_pow_left₀ ha.le hb 2) hu ha.le (sq_nonneg _)
  have v : (u+b)*a^3 ≤ 2*(b^2*u^2) := by
    nlinarith [mul_le_mul_of_nonneg_left r p.le, mul_le_mul_of_nonneg_left s q.le]
  rw [show 1/b^2-1/u^2 = (u-b)*(u+b)/(b^2*u^2) by field_simp; ring,
      abs_div,abs_mul,abs_of_pos (add_pos q p),abs_of_pos (show 0<b^2*u^2 by positivity)]
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [mul_le_mul_of_nonneg_left v (abs_nonneg (u-b))]

theorem clip (a x y : ℝ) (ha : 0<a) (hy : a ≤ y) :
    |1/(max a x)^2-1/y^2| ≤ 2*|y-x|/a^3 := by
  apply (root_error a (max a x) y ha (le_max_left _ _) hy).trans
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  rcases le_total a x with h|h
  · rw [max_eq_right h]
  · rw [max_eq_left h,abs_of_nonneg (sub_nonneg.mpr hy),
        abs_of_nonneg (sub_nonneg.mpr (h.trans hy))]
    linarith

theorem budget (r : ℝ) : 2 - 2 * exp (-r/2) ≤ r := by
  linarith [Real.add_one_le_exp (-r/2)]

theorem point (a x y : ℝ) :
    a*|x^2-y^2| ≤ (x-y)^2 + (a^2/2)*(x^2+y^2) := by
  rcases le_total 0 (x^2-y^2) with h|h
  · rw [abs_of_nonneg h]
    nlinarith [sq_nonneg (a*(x+y)-2*(x-y)),sq_nonneg (a*(x-y))]
  · rw [abs_of_nonpos h]
    nlinarith [sq_nonneg (a*(x+y)+2*(x-y)),sq_nonneg (a*(x-y))]

theorem variation {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (f g : Ω → ℝ) (a : ℝ) (ha : 0<a)
    (i : Integrable (fun t => |f t ^2 - g t ^2|) μ)
    (j : Integrable (fun t => (f t - g t)^2) μ)
    (k : Integrable (fun t => f t^2+g t^2) μ)
    (norm : (∫ t, f t^2+g t^2 ∂μ) = 2)
    (h : (∫ t, (f t - g t)^2 ∂μ) ≤ a^2) :
    (∫ t, |f t ^2 - g t ^2| ∂μ) / 2 ≤ a := by
  have v : a*(∫ t, |f t ^2 - g t ^2| ∂μ) ≤
      (∫ t, (f t-g t)^2 ∂μ) + a^2/2*(∫ t, f t^2+g t^2 ∂μ) := by
    rw [← integral_const_mul, ←integral_const_mul, ←integral_add j (k.const_mul _)]
    exact integral_mono (i.const_mul _) (j.add (k.const_mul _)) (fun t => point a (f t) (g t))
  rw [norm] at v
  apply le_of_mul_le_mul_left _ ha
  nlinarith

#print axioms estimate
#print axioms extrapolate
#print axioms root_error
#print axioms clip
#print axioms budget
#print axioms point
#print axioms variation
end Past

namespace Past
open Filter Topology
theorem intensity (p : ℝ → ℝ) (c u : ℝ) (hc : 0<c)
    (hp : AnalyticOnNhd ℝ p Set.univ) :
    ¬ (fun x => x*x*p x) =ᶠ[𝓝 u] (fun _ => c) := by
  intro he
  have h : AnalyticOnNhd ℝ (fun x => x*x*p x) Set.univ :=
    (analyticOnNhd_id.mul analyticOnNhd_id).mul hp
  have e := h.eq_of_eventuallyEq analyticOnNhd_const he
  have z := congrFun e 0
  exact hc.ne (by simpa only [zero_mul] using z)

theorem projection (u v w : ℝ) :
    ((-u+3*v-2*w)/2)^2 ≤ 3/2*(u^2+3*v^2+2*w^2) := by
  nlinarith [sq_nonneg (u+v),sq_nonneg (u-w),sq_nonneg (v+w)]

theorem coordinate (t x y z : ℝ) :
    let q := fun a b : ℝ => (t-a)^2 - (x-b)^2-y^2-z^2
    (-q (-6) 0+3*q (-5) 0-2*q (-4) (1/2)-15/2)/2=t-x := by
  dsimp
  ring

#print axioms intensity
#print axioms projection
#print axioms coordinate
end Past
