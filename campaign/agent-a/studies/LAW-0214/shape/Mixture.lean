import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Mixture

theorem square (t : ℝ) (ht : 0 ≤ t) :
    0 ≤ 98 + 363*(1/(t+1)) - 2738*(2/(t+2)) + 5547*(3/(t+3)) - 3267*(4/(t+4)) := by
  have p : 0 ≤ 2*(6-20*t+7*t^2)^2/((t+1)*(t+2)*(t+3)*(t+4)) := by positivity
  convert p using 1
  field_simp
  ring

variable {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
theorem four (f : Ω → ℝ) (hf : ∀ w, 0 ≤ f w)
    (X : ℝ → ℝ)
    (hi : ∀ x : ℝ, 0 < x → Integrable (fun w => x/(f w+x)) μ)
    (hX : ∀ x : ℝ, 0 < x → 1-X x = ∫ w, x/(f w+x) ∂μ) :
    0 ≤ 98 + 363*(1-X 1) - 2738*(1-X 2) + 5547*(1-X 3) - 3267*(1-X 4) := by
  have a := (integrable_const (μ:=μ) (98:ℝ)).add ((hi 1 (by norm_num)).const_mul 363)
  have b := a.sub ((hi 2 (by norm_num)).const_mul 2738)
  have c := b.add ((hi 3 (by norm_num)).const_mul 5547)
  have p : 0 ≤ ∫ w, (98 + 363*(1/(f w+1)) - 2738*(2/(f w+2)) +
           5547*(3/(f w+3)) - 3267*(4/(f w+4))) ∂μ :=
    integral_nonneg (fun w => square (f w) (hf w))
  rw [integral_sub _ ((hi 4 (by norm_num)).const_mul 3267),
      integral_add _ ((hi 3 (by norm_num)).const_mul 5547),
      integral_sub _ ((hi 2 (by norm_num)).const_mul 2738),
      integral_add (integrable_const _) ((hi 1 (by norm_num)).const_mul 363)] at p
  · simp only [integral_const_mul, integral_const, measureReal_univ_eq_one, one_smul] at p
    rw [hX 1 (by norm_num),hX 2 (by norm_num),hX 3 (by norm_num),hX 4 (by norm_num)]
    exact p
  · exact a
  · exact b
  · exact c

theorem finite {ι : Type} [Fintype ι] (g : ι → Ω → ℝ)
    (h : ∀ i, Integrable (g i) μ) (C : ℝ) (k : ι → ℝ)
    (s : ∀ w, 0 ≤ C + ∑ i, k i * g i w) :
    0 ≤ C + ∑ i, k i * ∫ w, g i w ∂μ := by
  have h' : ∀ i ∈ Finset.univ, Integrable (fun w => k i * g i w) μ :=
    fun i _ => (h i).const_mul _
  have p : 0 ≤ ∫ w, (C + ∑ i, k i * g i w) ∂μ := integral_nonneg s
  rw [integral_add (integrable_const _) (integrable_finset_sum _ h'),
      integral_finset_sum _ h'] at p
  simpa only [integral_const_mul, integral_const, measureReal_univ_eq_one, one_smul] using p


theorem margin {ι : Type} [Fintype ι] (k u v : ι → ℝ) (C e : ℝ)
    (dual : 0 ≤ C + ∑ i, k i * u i)
    (fit : ∀ i, |u i - v i| ≤ e) :
    -(C + ∑ i, k i * v i) ≤ (∑ i, |k i|) * e := by
  have q : (∑ i, k i * u i) - (∑ i, k i * v i) ≤ (∑ i, |k i|) * e := by
    rw [← Finset.sum_sub_distrib, Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i _
    rw [← mul_sub]
    apply le_trans (le_abs_self _)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (fit i) (abs_nonneg _)
  linarith

#print axioms square
#print axioms four
#print axioms finite
#print axioms margin
end Mixture
