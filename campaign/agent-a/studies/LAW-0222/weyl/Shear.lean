import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
namespace Shear
open MeasureTheory

-- Scalar and Dirac weights from the inherited two-insertion heat trace.
def weight (S D v : ℝ) := S*(1-2*v)^2 + D*(1-2*(1-2*v)^2)

theorem soft (S D ξ : ℝ) :
    (∫ v in (0:ℝ)..1, weight S D v - 2*S*ξ) = ((1-6*ξ)*S+D)/3 := by
  let p := fun v : ℝ => (S-2*D)*(v - 2*v^2 + 4*v^3/3) + (D-2*S*ξ)*v
  have h (v : ℝ) : HasDerivAt p (weight S D v - 2*S*ξ) v := by
    unfold p weight
    convert (((hasDerivAt_id' v).sub (((hasDerivAt_id' v).pow 2).const_mul 2) |>.add
      ((((hasDerivAt_id' v).pow 3).const_mul 4).div_const 3)).const_mul (S-2*D) |>.add
      ((hasDerivAt_id' v).const_mul (D-2*S*ξ))) using 1; ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun v _ => h v)
     (by unfold weight; exact Continuous.intervalIntegrable (by fun_prop) _ _)]
  unfold p
  ring

theorem slope (S D : ℝ) :
    (∫ v in (0:ℝ)..1, -(v*(1-v))*weight S D v) = -(S+3*D)/30 := by
  let p := fun v : ℝ => (2*D-S)*(v^2/2 - 5*v^3/3 + 2*v^4 - 4*v^5/5) - D*(v^2/2-v^3/3)
  have h (v : ℝ) : HasDerivAt p (-(v*(1-v))*weight S D v) v := by
    unfold p weight
    have a := (hasDerivAt_id' v).pow 2
    have b := (hasDerivAt_id' v).pow 3
    have c := (hasDerivAt_id' v).pow 4
    have d := (hasDerivAt_id' v).pow 5
    convert (((((a.div_const 2).sub ((b.const_mul 5).div_const 3)).add
      (c.const_mul 2)).sub ((d.const_mul 4).div_const 5)).const_mul (2*D-S) |>.sub
      (((a.div_const 2).sub (b.div_const 3)).const_mul D)) using 1; ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun v _ => h v)
     (by unfold weight; exact Continuous.intervalIntegrable (by fun_prop) _ _)]
  unfold p
  ring

def g (t : ℝ) := 1 + 5*t + 4*t^2
theorem paired (t : ℝ) (ht : 0 ≤ t) :
    t/(t+1)-4*(t/(t+1/4))+3 = 3/g t := by
  unfold g
  field_simp
  ring

theorem tangent (t x : ℝ) (ht : 0 ≤ t) (hx : 0 ≤ x) :
    3/g x - (3*(5+8*x)/g x^2)*(t-x) ≤ 3/g t := by
  have h : 0 ≤ 3*(t-x)^2*(21+40*x+16*x^2+20*t+32*x*t) := by positivity
  have gp : 0 < g x := by unfold g; positivity
  have tp : 0 < g t := by unfold g; positivity
  rw [← sub_nonneg, show 3/g t - (3/g x - (3*(5+8*x)/g x^2)*(t-x)) =
      3*(t-x)^2*(21+40*x+16*x^2+20*t+32*x*t)/(g t*g x^2) by
        field_simp
        unfold g
        ring]
  exact div_nonneg h (by positivity)

theorem moment (μ : Measure ℝ) [IsProbabilityMeasure μ] (x : ℝ) (hx : 0 ≤ x)
    (ht : ∀ᵐ t ∂μ, 0 ≤ t) (hm : (∫ t, t ∂μ) = x)
    (hi : Integrable (fun t => t) μ) (hf : Integrable (fun t => 3/g t) μ) :
    3/g x ≤ ∫ t, 3/g t ∂μ := by
  have h := integral_mono_ae ((integrable_const (3/g x)).sub
    ((hi.sub (integrable_const x)).const_mul (3*(5+8*x)/g x^2))) hf
    (ht.mono (fun t h => tangent t x h hx))
  have ih : Integrable (fun t => t - x) μ := hi.sub (integrable_const x)
  simp only [Pi.sub_apply] at h
  rw [integral_sub (integrable_const _) (ih.const_mul _),
    integral_const_mul, integral_sub hi (integrable_const _), hm] at h
  simpa using h

#print axioms soft
#print axioms slope
#print axioms paired
#print axioms tangent
#print axioms moment
end Shear

namespace Shear
open MeasureTheory
-- At fixed v the time integrand depends on r = exp(-τ v(1-v)/4).
theorem decrease (r s : ℝ) (hr : 0 ≤ r) (hrs : r ≤ s) (hs : s ≤ 1) :
    s^4 - 4*s + 3 ≤ r^4 - 4*r + 3 := by
  have hs0 := hr.trans hrs
  have hr1 := hrs.trans hs
  have hu : s^3+s^2*r+s*r^2+r^3 ≤ 4 := by
    have a : s^2 ≤ 1 := by nlinarith
    have b : r^2 ≤ 1 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_right a hs0, mul_le_mul_of_nonneg_right a hr,
      mul_le_mul_of_nonneg_right b hs0, mul_le_mul_of_nonneg_right b hr]
  nlinarith [mul_nonneg (sub_nonneg.mpr hrs) (sub_nonneg.mpr hu)]

-- Monotone pair kernel f and antitone mass tilt w under any base probability.
theorem tilt (μ : Measure ℝ) [IsProbabilityMeasure μ] (f w : ℝ → ℝ)
    (hf : Monotone f) (hw : Antitone w) (i : Integrable f μ) (j : Integrable w μ)
    (k : Integrable (fun t => f t * w t) μ) :
    (∫ t, f t * w t ∂μ) ≤ (∫ t, f t ∂μ) * (∫ t, w t ∂μ) := by
  have h (s : ℝ) :
      (∫ t, f t * w t ∂μ) + f s*w s ≤ (∫ t, f t ∂μ)*w s + f s*(∫ t, w t ∂μ) := by
    have b (t : ℝ) : f t * w t + f s*w s ≤ f t*w s + f s*w t := by
      rcases le_total t s with a|a
      · nlinarith [mul_nonneg (sub_nonneg.mpr (hf a)) (sub_nonneg.mpr (hw a))]
      · nlinarith [mul_nonneg (sub_nonneg.mpr (hf a)) (sub_nonneg.mpr (hw a))]
    have u := integral_mono (k.add (integrable_const (f s*w s)))
      ((i.mul_const (w s)).add (j.const_mul (f s))) b
    simp only [Pi.add_apply] at u
    rw [integral_add k (integrable_const _), integral_add (i.mul_const _) (j.const_mul _),
      integral_mul_const, integral_const_mul] at u
    simpa [integral_mul_const] using u
  have u := integral_mono ((integrable_const (∫ t, f t*w t ∂μ)).add k)
    ((j.const_mul (∫ t, f t ∂μ)).add (i.mul_const (∫ t, w t ∂μ))) h
  simp only [Pi.add_apply] at u
  rw [integral_add (integrable_const _) k, integral_add (j.const_mul _) (i.mul_const _),
    integral_mul_const, integral_const_mul] at u
  simp at u
  linarith
#print axioms decrease
#print axioms tilt
end Shear
