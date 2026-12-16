import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic

noncomputable section
namespace Atom
def a (s w q : ℝ) := 1-w*q/(s+q)
def p (s w q : ℝ) := a s w (4*q)-4*a s w q+3
def cost (s : ℝ) := (4*s^2+5*s+1)/3
def ratio (s : ℝ) := (s+1)/(16*s+1)

theorem pair (s w q : ℝ) (hs : s>0) (hq : q>0) :
    p s w q = 12*w*q^2/((s+4*q)*(s+q)) := by
  unfold p a
  field_simp
  ring

theorem fit (s w : ℝ) (hs : s>0) :
    p s w (1/16) = ratio s * p s w (1/4) ∧
    w = p s w (1/4)*cost s := by
  rw [pair s w (1/16) hs (by norm_num),pair s w (1/4) hs (by norm_num)]
  unfold ratio cost
  constructor <;> field_simp <;> ring

theorem recover (s : ℝ) (hs : s>0) :
    (1-ratio s)/(16*ratio s-1)=s := by
  apply (div_eq_iff (show 16*ratio s-1≠0 by
    rw [show 16*ratio s-1=15/(16*s+1) by unfold ratio; field_simp; ring]
    positivity)).mpr
  unfold ratio
  field_simp
  ring

theorem zero (s w : ℝ) (hs : 0<s) (hw : 1<w) :
    a s w (s/(w-1))=0 := by
  have q : 0<w-1 := by linarith
  unfold a
  field_simp
  ring

theorem ratio_support (s t : ℝ) (hs : 0≤s) (ht : 0≤t) :
    ratio s ≥ ratio t - 15*(s-t)/(16*t+1)^2 := by
  apply sub_nonneg.mp
  rw [show ratio s-(ratio t-15*(s-t)/(16*t+1)^2)=
    240*(s-t)^2/((16*t+1)^2*(16*s+1)) by unfold ratio; field_simp; ring]
  positivity

theorem weight_support (s t : ℝ) :
    cost s ≥ cost t + (8*t+5)*(s-t)/3 := by
  unfold cost
  nlinarith [sq_nonneg (s-t)]

theorem loss_support (s t x : ℝ) (hs : 0≤s) (ht : 0≤t)
    (hx : 0<x) (hu : x≤1/4) :
    cost s/(s+x) ≥ cost t/(t+x)+(4-(4*x^2-5*x+1)/(t+x)^2)*(s-t)/3 := by
  have r : 0≤4*x^2-5*x+1 := by nlinarith [mul_nonneg (show 0≤1-x by linarith) (show 0≤1-4*x by linarith)]
  apply sub_nonneg.mp
  rw [show cost s/(s+x)-(cost t/(t+x)+(4-(4*x^2-5*x+1)/(t+x)^2)*(s-t)/3)=
    (4*x^2-5*x+1)*(s-t)^2/(3*(t+x)^2*(s+x)) by unfold cost; field_simp; ring]
  positivity

#print axioms pair
#print axioms fit
#print axioms recover
#print axioms zero
#print axioms ratio_support
#print axioms weight_support
#print axioms loss_support
-- The probability measure here is the f-weighted law.
open MeasureTheory
theorem support_mean {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω)
    [IsProbabilityMeasure μ] (S : Ω → ℝ) (hs : Integrable S μ)
    (f : ℝ → ℝ) (hf : Integrable (fun w => f (S w)) μ)
    (t c : ℝ) (support : ∀ w, f t + c*(S w-t) ≤ f (S w)) :
    f t + c*((∫ w, S w ∂μ)-t) ≤ ∫ w, f (S w) ∂μ := by
  have i : Integrable (fun w => S w-t) μ := hs.sub (integrable_const t)
  have hi : Integrable (fun w => c*(S w-t)) μ := i.const_mul c
  have k := integral_mono ((integrable_const (f t)).add hi) hf support
  change (∫ w, f t + c*(S w-t) ∂μ) ≤ _ at k
  rw [integral_add (integrable_const _) hi, integral_const_mul,
    integral_sub hs (integrable_const _)] at k
  simpa using k
#print axioms support_mean
end Atom
