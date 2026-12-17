import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Reader

-- At typical sites there is a size bias by normalized count y.
theorem bad (y d : ℝ) (hy : 0 ≤ y) (hd : 0 < d) (err : d ≤ |y-1|) :
    d^2*y ≤ (1+d)*(y-1)^2 := by
  rcases le_abs.mp err with h|h
  · have e := mul_nonneg (show 0 ≤ y-1-d by linarith)
      (show 0 ≤ (1+d)*(y-1)+d by nlinarith)
    linarith
  · have e := mul_nonneg (show 0 ≤ 1+d-y by linarith)
      (show 0 ≤ (y-1)^2 by positivity)
    nlinarith [mul_nonneg hy (show 0 ≤ (y-1)^2-d^2 by nlinarith)]

variable {Ω : Type*} [MeasurableSpace Ω]

theorem biased (μ : Measure Ω) (y z : Ω → ℝ) (d : ℝ)
    (hd : 0 < d) (hy : ∀ x, 0 ≤ y x)
    (hz : ∀ x, z x = 0 ∨ z x = y x ∧ d ≤ |y x-1|)
    (iz : Integrable z μ) (iv : Integrable (fun x => (y x-1)^2) μ) :
    d^2*(∫ x, z x ∂μ) ≤ (1+d)*(∫ x, (y x-1)^2 ∂μ) := by
  rw [← integral_const_mul, ← integral_const_mul]
  refine integral_mono (iz.const_mul _) (iv.const_mul _) (fun x => ?_)
  rcases hz x with h|⟨h,e⟩
  · rw [h, mul_zero]
    positivity
  · rw [h]
    exact bad _ _ (hy x) hd e

-- relative density within 1 percent implies cubic scale error <0.34 percent
theorem invert (x y : ℝ) (hx : 0<x) (hy : 99/100≤y) (hi : y≤101/100)
    (h : x^3*y=1) : 9966/10000<x ∧ x<10034/10000 := by
  constructor
  · by_contra! e
    have a : x^3 ≤ (9966/10000 : ℝ)^3 := pow_le_pow_left₀ hx.le e _
    nlinarith [mul_le_mul_of_nonneg_right hi (show 0≤x^3 by positivity)]
  · by_contra! e
    have a : (10034/10000 : ℝ)^3 ≤ x^3 := pow_le_pow_left₀ (by norm_num) e _
    nlinarith [mul_le_mul_of_nonneg_right hy (show 0≤x^3 by positivity)]

-- variation estimate of a radial slice for cube overlaps
theorem variation (r s f g R : ℝ)
    (hs : 0≤s) (h : s≤r) (hr : r≤R)
    (hf : 0≤f) (hg : f≤g) (hm : g≤1) :
    |r*f-s*g| ≤ (r-s)+R*(g-f) := by
  rw [abs_le]
  constructor <;> nlinarith

-- Chord support supplies an upper bound on scale on the entire bin.
theorem bin (r s A c : ℝ) (hs : A≤s) (hc : c≤4) (ha : 0≤A)
    (h : 2*r^2=A*c) : r^2≤2*s := by nlinarith

-- Changing the first transfer by any positive factor can be exactly undone.
theorem memory (w v : ℝ) (h : 0<w) : w*(v/w)=v := by field_simp

#print axioms bad
#print axioms biased
#print axioms invert
#print axioms variation
#print axioms bin
#print axioms memory

-- Survey count y, launch count x. Two squares avoid any independence assumption.
theorem causal (x y z d : ℝ) (hd : 0<d)
    (hz : z=0 ∨ z=x ∧ d ≤ |y-1|) :
    d^2*z ≤ (1+d/2)*(y-1)^2+d/2*(x-1)^2 := by
  rcases hz with h|⟨h,e⟩
  · rw [h, mul_zero]
    positivity
  · rw [h]
    have b : d^2 ≤ (y-1)^2 := by
      simpa only [sq_abs] using pow_le_pow_left₀ hd.le e 2
    linarith [mul_nonneg hd.le (sq_nonneg (x-1-d)),mul_le_mul_of_nonneg_left b hd.le]
#print axioms causal
end Reader
