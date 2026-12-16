import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Real
namespace Flux
variable {X : Type*}

def line (A : X → X → ℝ) (x y : X) : List X → ℝ
| [] => A x y
| u :: tail => A x u + line A u y tail

theorem ward (A : X → X → ℝ) (f : X → ℝ) (x y : X) (p : List X) :
    let B := fun u v => A u v + (f v - f u)
    line B x y p - B x y = line A x y p - A x y := by
  dsimp only
  induction p generalizing x with
  | nil => simp [line]
  | cons u tail ih =>
    simp only [line]
    linarith [ih u]
theorem sinUpper {x : ℝ} (hx : 0 ≤ x) : sin x ≤ x := by
  have h := intervalIntegral.integral_mono_on hx
    (continuous_cos.intervalIntegrable 0 x)
    (show IntervalIntegrable (fun _ : ℝ => (1:ℝ)) MeasureTheory.volume 0 x from intervalIntegrable_const)
    (fun z _ => cos_le_one z)
  rw [integral_cos,intervalIntegral.integral_const] at h
  simpa using h

theorem cosLowNonneg {x : ℝ} (hx : 0 ≤ x) : 1-x^2/2 ≤ cos x := by
  have h := intervalIntegral.integral_mono_on hx
    (continuous_sin.intervalIntegrable 0 x)
    (show IntervalIntegrable (fun z : ℝ => z) MeasureTheory.volume 0 x by
      apply Continuous.intervalIntegrable;fun_prop)
    (fun _ hz => sinUpper hz.1)
  rw [integral_sin, integral_id] at h
  norm_num at h
  linarith

theorem cosLower (x : ℝ) : 1-x^2/2 ≤ cos x := by
  rcases le_total 0 x with h | h
  · exact cosLowNonneg h
  have a := cosLowNonneg (neg_nonneg.mpr h)
  rw [cos_neg] at a
  linarith

#print axioms sinUpper
#print axioms cosLowNonneg
#print axioms cosLower


theorem sinLower {x : ℝ} (hx : 0 ≤ x) : x-x^3/6 ≤ sin x := by
  have h := intervalIntegral.integral_mono_on hx
    (show IntervalIntegrable (fun z : ℝ => 1-z^2/2) MeasureTheory.volume 0 x by
      apply Continuous.intervalIntegrable; fun_prop)
    (continuous_cos.intervalIntegrable 0 x)
    (fun _ hz => cosLowNonneg hz.1)
  rw [intervalIntegral.integral_sub intervalIntegrable_const (by apply Continuous.intervalIntegrable;fun_prop),
    intervalIntegral.integral_const, intervalIntegral.integral_div,integral_pow,integral_cos] at h
  norm_num at h
  linarith

theorem lossPositive {x : ℝ} (hx : 0 ≤ x) : x^2/2-x^4/24 ≤ 1-cos x := by
  have h := intervalIntegral.integral_mono_on hx
    (show IntervalIntegrable (fun z : ℝ => z-z^3/6) MeasureTheory.volume 0 x by
      apply Continuous.intervalIntegrable; fun_prop)
    (continuous_sin.intervalIntegrable 0 x)
    (fun _ hz => sinLower hz.1)
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop), integral_id,
      intervalIntegral.integral_div,integral_pow,integral_sin] at h
  norm_num at h
  linarith

theorem loss (x : ℝ) : x^2/2-x^4/24 ≤ 1-cos x := by
  rcases le_total 0 x with h | h
  · exact lossPositive h
  have a := lossPositive (neg_nonneg.mpr h)
  rw [cos_neg] at a
  linarith

theorem parity (x y : ℝ) :
    x^2/2-x^4/24-y^2/2 ≤ 1-(cos (x+y)+cos (x-y))/2 := by
  rw [cos_add, cos_sub]
  have h : 1-cos x*cos y ≥ 1-cos x - (1-cos y) := by
    nlinarith [mul_nonneg (show 0 ≤ 1+cos x by linarith [neg_one_le_cos x]) (sub_nonneg.mpr (cos_le_one y))]
  linarith [loss x, cosLower (x:=y)]

theorem areaTwo :
    (∫ x : ℝ in (0:ℝ)..1, x^3-x^4) * (∫ y : ℝ in (0:ℝ)..1, y-y^2) *
    (∫ t : ℝ in (-1:ℝ)..1, t^2) / 16 = 1/2880 := by
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop),intervalIntegral.integral_sub
      (by apply Continuous.intervalIntegrable;fun_prop) (by apply Continuous.intervalIntegrable;fun_prop),
      integral_pow, integral_pow,integral_id,integral_pow,integral_pow]
  norm_num

theorem areaFour :
    (∫ x : ℝ in (0:ℝ)..1, x^5-2*x^6+x^7) * (∫ y : ℝ in (0:ℝ)..1, y^2-2*y^3+y^4) *
    (∫ t : ℝ in (-1:ℝ)..1, t^4) / 256 = 1/3225600 := by
  rw [intervalIntegral.integral_add (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop),intervalIntegral.integral_add
      (by apply Continuous.intervalIntegrable;fun_prop) (by apply Continuous.intervalIntegrable;fun_prop),
      intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop),intervalIntegral.integral_sub
      (by apply Continuous.intervalIntegrable;fun_prop) (by apply Continuous.intervalIntegrable;fun_prop),
      intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul]
  simp only [integral_pow]
  norm_num

#print axioms ward
#print axioms sinLower
#print axioms lossPositive
#print axioms loss
#print axioms parity
#print axioms areaTwo
#print axioms areaFour

theorem harmonic (x : ℝ) : 1-cos (6*x) ≤ 36*(1-cos x) := by
  have a : 1-cos (3*x) ≤ 9*(1-cos x) := by
    rw [cos_three_mul]
    nlinarith [mul_nonneg (sq_nonneg (cos x - 1)) (show 0 ≤ cos x+2 by linarith [neg_one_le_cos x])]
  rw [show 6*x = 2*(3*x) by ring,cos_two_mul]
  nlinarith [sq_nonneg (cos (3*x)-1)]

#print axioms harmonic
end Flux
