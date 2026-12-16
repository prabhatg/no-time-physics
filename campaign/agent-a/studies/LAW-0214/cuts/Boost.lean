import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith

open MeasureTheory Filter
namespace Cut
variable {M : Type*} [MeasurableSpace M] {μ : Measure M} [IsFiniteMeasure μ]

noncomputable def obs (x : ℝ) : ℝ := 1 / (1+x)

theorem obsInt (x : M → ℝ) (xm : Measurable x) (xp : ∀ᵐ i ∂μ, 0 ≤ x i) :
    Integrable (fun i => obs (x i)) μ := by
  apply (integrable_const (μ := μ) (1 : ℝ)).mono'
  · exact (measurable_const.div (measurable_const.add xm)).aestronglyMeasurable
  · filter_upwards [xp] with i hi
    rw [Real.norm_eq_abs, obs, abs_of_nonneg (by positivity)]
    exact (div_le_iff₀ (by linarith : 0 < 1+x i)).mpr (by linarith)

def same (μ : Measure M) (x : M → ℝ) : Prop :=
  (∫ i, obs (x i) ∂μ) = ∫ i, obs (2*x i) ∂μ

theorem null_component (x : M → ℝ) (xm : Measurable x)
    (xp : ∀ᵐ i ∂μ, 0 ≤ x i) (inv : same μ x) :
    ∀ᵐ i ∂μ, x i = 0 := by
  have hi := obsInt x xm xp
  have hj := obsInt (μ := μ) (fun i => 2*x i) (measurable_const.mul xm)
    (by filter_upwards [xp] with i hi'; positivity)
  have h : ∀ᵐ i ∂μ, 0 ≤ obs (x i) - obs (2*x i) := by
    filter_upwards [xp] with i he
    exact sub_nonneg.mpr (one_div_le_one_div_of_le (by linarith) (by linarith))
  have hzero : (∫ i, obs (x i) - obs (2*x i) ∂μ) = 0 := by
    rw [integral_sub hi hj, sub_eq_zero]
    exact inv
  have z := (integral_eq_zero_iff_of_nonneg_ae h (hi.sub hj)).mp hzero
  filter_upwards [xp, z] with i hp hz
  change obs (x i) - obs (2*x i) = 0 at hz
  by_contra hne
  have hp' := lt_of_le_of_ne hp (Ne.symm hne)
  have hl : obs (2*x i) < obs (x i) :=
    one_div_lt_one_div_of_lt (by linarith) (by linarith)
  exact (sub_pos.mpr hl).ne' hz

theorem rest (e z : M → ℝ) (em : Measurable e) (zm : Measurable z)
    (future : ∀ᵐ i ∂μ, |z i| ≤ e i)
    (boost : same μ (fun i => e i + z i)) (back : same μ (fun i => e i - z i)) :
    ∀ᵐ i ∂μ, e i = 0 ∧ z i = 0 := by
  have hp := null_component (μ := μ) (fun i => e i + z i) (em.add zm)
    (by filter_upwards [future] with i h; linarith [(abs_le.mp h).1]) boost
  have hm := null_component (μ := μ) (fun i => e i - z i) (em.sub zm)
    (by filter_upwards [future] with i h; linarith [(abs_le.mp h).2]) back
  filter_upwards [hp,hm] with i f g
  constructor <;> linarith

#print axioms obsInt
#print axioms null_component
#print axioms rest
end Cut

namespace Cut
theorem switchBound (T E g : ℝ) (ht : 0 ≤ T) (hg : 0 ≤ g) :
    2*T*E*Real.exp (-((T*(E+g))^2)) ≤ 1 := by
  rw [Real.exp_neg, ← div_eq_mul_inv, div_le_iff₀ (Real.exp_pos _), one_mul]
  nlinarith [Real.add_one_le_exp ((T*(E+g))^2), sq_nonneg (T*(E+g)-1)]

theorem integrated (ν : Measure ℝ) [IsFiniteMeasure ν] (T g : ℝ)
    (ht : 0 ≤ T) (hg : 0 ≤ g) (he : ∀ᵐ E ∂ν, 0 ≤ E) :
    (∫ E, 2*T*E*Real.exp (-((T*(E+g))^2)) ∂ν) ≤ ν.real Set.univ := by
  let f := fun E : ℝ => 2*T*E*Real.exp (-((T*(E+g))^2))
  have hle : ∀ᵐ E ∂ν, f E ≤ 1 := by
    filter_upwards [he] with E h
    exact switchBound T E g ht hg
  have hi : Integrable f ν := by
    apply (integrable_const (μ := ν) (1 : ℝ)).mono'
    · exact (show Continuous f by unfold f; fun_prop).aestronglyMeasurable
    filter_upwards [he,hle] with E h h'
    have hp : 0 ≤ f E := by unfold f; positivity
    rwa [Real.norm_eq_abs,abs_of_nonneg hp]
  have b := integral_mono_ae hi (integrable_const (μ := ν) (1 : ℝ)) hle
  simpa [integral_const] using b

#print axioms switchBound
#print axioms integrated
end Cut
