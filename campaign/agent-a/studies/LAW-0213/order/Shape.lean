import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real MeasureTheory
namespace Shape

theorem obstruction (U : ℝ → ℝ)
    (up : ∀ {x y}, 0 < x → x ≤ y → U x ≤ U y)
    (sub : ∀ {x y}, 0 < x → x ≤ y → x*U y ≤ y*U x)
    (x y : ℝ) (hx : 0 < x) (hy : 0 < y)
    (one : U x = 1/101) (paired : 4*U y - U (4*y) = 1/20) :
    101*x ≤ 60*y := by
  have h : 1/20 ≤ 3*U y := by linarith [up hy (show y ≤ 4*y by linarith)]
  have xy : x ≤ y := by
    by_contra! h'
    linarith [up hy h'.le]
  have bound := sub hx xy
  rw [one] at bound
  linarith [mul_le_mul_of_nonneg_left h hx.le]

theorem laplacePoint (x y t : ℝ) (hx : 0 < x) (hxy : x ≤ y) (ht : 0 < t) :
    1-exp (-(x*t)) ≤ 1-exp (-(y*t)) ∧ x*(1-exp (-(y*t))) ≤ y*(1-exp (-(x*t))) := by
  constructor
  · exact sub_le_sub_left (exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_right hxy ht.le))) 1
  have a := mul_le_mul_of_nonneg_right (add_one_le_exp (x*t-y*t)) (exp_pos (-(x*t))).le
  have b := mul_le_mul_of_nonneg_right (add_one_le_exp (x*t)) (exp_pos (-(x*t))).le
  rw [←exp_add, show x*t-y*t + -(x*t) = -(y*t) by ring] at a
  rw [←exp_add, add_neg_cancel, exp_zero] at b
  linarith [mul_le_mul_of_nonneg_left a hx.le, mul_le_mul_of_nonneg_left b (sub_nonneg.mpr hxy)]

theorem shearPoint (x y t : ℝ) (hx : 0 < x) (hxy : x ≤ y) (ht : 0 < t) :
    x/(t+x) ≤ y/(t+y) ∧ x*(y/(t+y)) ≤ y*(x/(t+x)) := by
  have hy := hx.trans_le hxy
  constructor
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  · rw [←mul_div_assoc,←mul_div_assoc,div_le_div_iff₀ (by positivity) (by positivity)]
    linarith [mul_le_mul_of_nonneg_left hxy (show 0 ≤ x*y by positivity)]

theorem mixed {α : Type} [MeasurableSpace α] (μ : Measure α) (f : ℝ → α → ℝ)
    (i : ∀ x, 0 < x → Integrable (f x) μ)
    (point : ∀ x y, 0 < x → x ≤ y → ∀ w, f x w ≤ f y w ∧ x*f y w ≤ y*f x w)
    (x y : ℝ) (hx : 0 < x) (hy : 0 < y)
    (one : (∫ w, f x w ∂μ) = 1/101)
    (paired : 4*(∫ w, f y w ∂μ) - (∫ w, f (4*y) w ∂μ) = 1/20) :
    101*x ≤ 60*y := by
  refine obstruction (fun z => ∫ w, f z w ∂μ) ?_ ?_ x y hx hy one paired
  · intro a b ha hab
    exact integral_mono (i a ha) (i b (ha.trans_le hab)) (fun w => (point a b ha hab w).1)
  · intro a b ha hab
    rw [←integral_const_mul, ←integral_const_mul]
    exact integral_mono ((i b (ha.trans_le hab)).const_mul a) ((i a ha).const_mul b)
      (fun w => (point a b ha hab w).2)
#print axioms mixed
#print axioms laplacePoint
#print axioms shearPoint
end Shape
