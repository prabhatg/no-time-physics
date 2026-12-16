import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory
namespace Shell
-- Common angular parameter, zero shell density below its minimum time.
theorem radial (t s h : ℝ) (ht : 0<t) (hs : 0≤s) (sh : s≤h) :
    0 ≤ t - √(t^2-s) ∧ t - √(t^2-s) ≤ h/t ∧
    √(t^2-s)*(t-√(t^2-s)) ≤ h := by
  have hh := hs.trans sh
  refine ⟨sub_nonneg.mpr ((sqrt_le_iff).mpr ⟨ht.le, by linarith⟩), ?_, ?_⟩
  · rw [le_div_iff₀ ht]
    have q := (sqrt_le_iff).mpr (show 0≤t ∧ t^2-s ≤ t^2 from ⟨ht.le, by linarith⟩)
    by_cases g : 0≤t^2-s
    · nlinarith [sq_sqrt g,mul_le_mul_of_nonneg_left q (sqrt_nonneg (t^2-s))]
    · nlinarith [mul_nonneg ht.le (sqrt_nonneg (t^2-s))]
  · by_cases g : 0≤t^2-s
    · nlinarith [sq_sqrt g, sq_nonneg (t-√(t^2-s))]
    · rw [sqrt_eq_zero_of_nonpos (le_of_not_ge g)]
      simpa using hh

-- Integrate the worst high-time deficit. The origin is handled by the missing first slice.
theorem upper (r : ℝ) (hr : 0<r) (h1 : r≤1) :
    (∫ t in (0:ℝ)..r, t) + (∫ t in r..1, r^2/t) =
    r^2/2-r^2*log r := by
  have a : (∫ t in r..1, r^2/t) = r^2*log 1-r^2*log r := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun x : ℝ => r^2*log x)
    · intro t ht
      rw [Set.uIcc_of_le h1] at ht
      have p := hr.trans_le ht.1
      convert (hasDerivAt_log p.ne').const_mul (r^2) using 1
    · apply ContinuousOn.intervalIntegrable
      intro t ht
      rw [Set.uIcc_of_le h1] at ht
      exact continuousWithinAt_const.div continuousWithinAt_id (hr.trans_le ht.1).ne'
  rw [a, integral_id, log_one]
  ring

theorem estimate (x y t r h : ℝ) (f : |x|≤1) (g : |x-y|≤t-r)
    (hr : 0≤r) (hd : r*(t-r)≤h) :
    |t*x-r*y| ≤ (t-r)+h := by
  rw [show t*x-r*y=(t-r)*x+r*(x-y) by ring]
  have ht := (abs_nonneg _).trans g
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul, abs_of_nonneg ht, abs_of_nonneg hr]
  nlinarith [mul_le_mul_of_nonneg_left f ht,mul_le_mul_of_nonneg_left g hr]

-- The count bound can use any second moment, including interference.
variable {Ω : Type*} [MeasurableSpace Ω]
theorem bilinear (μ : Measure Ω) (x f : Ω → ℝ) (a : ℝ)
    (i : Integrable (fun w => (x w)^2) μ)
    (j : Integrable f μ) (k : Integrable x μ)
    (b : ∀ w, f w = 1 ∨ (x w = 0 ∧ f w = 0)) :
    2*a*(∫ w, x w ∂μ) - a^2*(∫ w, f w ∂μ) ≤ ∫ w, (x w)^2 ∂μ := by
  rw [← integral_const_mul, ← integral_const_mul,
      ← integral_sub (k.const_mul _) (j.const_mul _)]
  apply integral_mono ((k.const_mul _).sub (j.const_mul _)) i
  intro w
  dsimp
  rcases b w with h|⟨h,q⟩
  · rw [h]; nlinarith [sq_nonneg (x w-a)]
  · simp [h,q]

theorem lower (m p q : ℝ) (hp : 0<p) (e : ∀ a : ℝ, 2*a*m-a^2*p≤q) :
    m^2/p ≤ q := by
  have h := e (m/p)
  convert h using 1
  field_simp [hp.ne']
  ring

#print axioms radial
#print axioms upper
#print axioms estimate
#print axioms bilinear
#print axioms lower
end Shell
