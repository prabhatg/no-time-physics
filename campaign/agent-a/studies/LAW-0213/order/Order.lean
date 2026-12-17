import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real MeasureTheory
noncomputable section
namespace Count

-- Exactly sum the retained jth layer over the excess original point count.
theorem layer (a e : ℝ) (j : ℕ) :
    HasSum (fun m : ℕ => exp (-a) * a^(m+j) / ((m+j).factorial : ℝ) *
      ((m+j).choose j : ℝ) * e^j * (1-e)^m)
      (exp (-(a*e)) * (a*e)^j / (j.factorial : ℝ)) := by
  have h := NormedSpace.expSeries_hasSum_exp (𝕂 := ℝ) (a*(1-e))
  rw [←Real.exp_eq_exp_ℝ] at h
  have s := h.mul_left (exp (-a)*(a*e)^j / (j.factorial : ℝ))
  have result : exp (-a)*(a*e)^j / (j.factorial : ℝ) * exp (a*(1-e)) =
      exp (-(a*e)) * (a*e)^j / (j.factorial : ℝ) := by
    rw [show -(a*e) = -a + a*(1-e) by ring, exp_add]
    ring
  rw [result] at s
  refine s.congr_fun ?_
  intro m
  rw [NormedSpace.expSeries_apply_eq_div, pow_add, mul_pow, mul_pow]
  have b : ((m+j).choose j : ℝ) * (m.factorial : ℝ) * (j.factorial : ℝ) =
      ((m+j).factorial : ℝ) := by exact_mod_cast Nat.add_choose_mul_factorial_mul_factorial m j
  have h1 : (0:ℝ) < m.factorial := by exact_mod_cast Nat.factorial_pos m
  have h2 : (0:ℝ) < j.factorial := by exact_mod_cast Nat.factorial_pos j
  have h3 : (0:ℝ) < (m+j).factorial := by exact_mod_cast Nat.factorial_pos (m+j)
  field_simp
  rw [←b]
  ring

theorem lapse (r a b : ℝ) (hr : 0 < r) :
    (∫ u in a..b, √((deriv (fun s => r*sinh s) u)^2 -
                       (deriv (fun s => r*cosh s) u)^2)) = (b-a)*r := by
  have speed : ∀ u, √((deriv (fun s => r*sinh s) u)^2 -
                 (deriv (fun s => r*cosh s) u)^2) = r := by
    intro u
    rw [((hasDerivAt_sinh u).const_mul r).deriv, ((hasDerivAt_cosh u).const_mul r).deriv,
        mul_pow, mul_pow, ← mul_sub, cosh_sq_sub_sinh_sq, mul_one, Real.sqrt_sq hr.le]
  simp_rw [speed]
  rw [intervalIntegral.integral_const,smul_eq_mul]

theorem infer (r u : ℝ) (hr : 0 < r) (hu : 0 < u) :
    (2*r*sinh u)^4 / ((2*r*sinh (2*u))^2 - 4*(2*r*sinh u)^2) = r^2 := by
  have c := cosh_sq_sub_sinh_sq u
  have f : (2*r*sinh (2*u))^2 - 4*(2*r*sinh u)^2 = 16*r^2*(sinh u)^4 := by
    rw [sinh_two_mul]
    linear_combination (16*r^2*(sinh u)^2)*c
  have hp := sinh_pos_iff.mpr hu
  rw [f,div_eq_iff (by positivity : 16*r^2*(sinh u)^4 ≠ 0)]
  ring

theorem balance (r g : ℝ) (hr : 0 < r) :
    exp (-(2*π)*(r*g)) = exp (-(2*π*r)*g) ∧ r*(1/(2*π*r))=1/(2*π) := by
  constructor
  · congr 1; ring
  · field_simp; ring

def gap (x : ℝ) := 3-4*exp (-x)+(exp (-x))^4

theorem grows (x y : ℝ) (hx : 0 ≤ x) (h : x < y) : gap x < gap y := by
  let a := exp (-x)
  let b := exp (-y)
  have p : 0 < b := exp_pos _
  have l : b < a := Real.exp_lt_exp.mpr (by linarith)
  have u : a ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have b2 : b^2 < 1 := by nlinarith
  have a2 : a^2 ≤ 1 := by nlinarith
  have b3 : b^3 < 1 := by nlinarith [mul_lt_mul_of_pos_right b2 p]
  have a3 : a^3 ≤ 1 := by nlinarith [mul_le_mul_of_nonneg_right a2 (p.trans l).le]
  have g : 0 < 4-a^3-b^3-a*b^2-b*a^2 := by
    nlinarith [mul_le_mul_of_nonneg_right a2 p.le, mul_le_mul_of_nonneg_right b2.le (p.trans l).le]
  change 3-4*a+a^4 < 3-4*b+b^4
  nlinarith only [mul_pos (sub_pos.mpr l) g]

theorem monotone {α : Type} [MeasurableSpace α] (μ : Measure α) [IsProbabilityMeasure μ]
    (t : α → ℝ) (hp : ∀ w, 0 < t w) (mt : Measurable t) (x y : ℝ) (hx : 0 ≤ x) (h : x < y) :
    (∫ w, gap (x*t w) ∂μ) < ∫ w, gap (y*t w) ∂μ := by
  have ig (z : ℝ) (hz : 0 ≤ z) : Integrable (fun w => gap (z*t w)) μ := by
    apply (integrable_const (8:ℝ)).mono'
    · apply Measurable.aestronglyMeasurable; unfold gap; fun_prop
    filter_upwards with w
    have p := mul_nonneg hz (hp w).le
    have s := exp_pos (-(z*t w))
    have f := Real.exp_le_one_iff.mpr (neg_nonpos.mpr p)
    have k := pow_le_one₀ s.le f (n:=4)
    rw [Real.norm_eq_abs,abs_le]
    unfold gap
    constructor <;> nlinarith [sq_nonneg (exp (-(z*t w))^2)]
  have lt (w : α) := grows _ _ (mul_nonneg hx (hp w).le) (mul_lt_mul_of_pos_right h (hp w))
  rw [←sub_pos, ← integral_sub (ig y (hx.trans h.le)) (ig x hx)]
  refine (integral_pos_iff_support_of_nonneg (fun w => (sub_pos.mpr (lt w)).le)
         ((ig y (hx.trans h.le)).sub (ig x hx))).mpr ?_
  have su : Function.support (fun w => gap (y*t w)-gap (x*t w)) = Set.univ := by
    ext w
    simp [Function.mem_support, (sub_pos.mpr (lt w)).ne']
  rw [su,measure_univ]
  exact zero_lt_one
#print axioms monotone
#print axioms layer
#print axioms lapse
#print axioms infer
end Count
