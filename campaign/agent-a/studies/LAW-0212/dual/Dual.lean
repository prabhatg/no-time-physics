import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
open MeasureTheory
namespace Bang

theorem sharp {α : Type} [MeasurableSpace α] (μ : Measure α)
    (cost gain sel competitor : α → ℝ)
    (bounds : ∀ x, 0 ≤ competitor x ∧ competitor x ≤ 1)
    (saturate : ∀ x, sel x * gain x = max (gain x) 0)
    (i₁ : Integrable (fun x => competitor x * cost x) μ)
    (i₂ : Integrable (fun x => sel x * cost x) μ)
    (i₃ : Integrable (fun x => competitor x * gain x) μ)
    (i₄ : Integrable (fun x => sel x * gain x) μ)
    (b : ℝ)
    (bench : (∫ x, sel x * cost x + sel x * gain x ∂μ) = b)
    (matchBudget : (∫ x, competitor x * cost x + competitor x * gain x ∂μ) = b) :
    (∫ x, sel x * cost x ∂μ) = b - (∫ x, max (gain x) 0 ∂μ) ∧
    (∫ x, sel x * cost x ∂μ) ≤ (∫ x, competitor x * cost x ∂μ) := by
  have h : (∫ x, competitor x * gain x ∂μ) ≤ (∫ x, sel x * gain x ∂μ) := by
    apply integral_mono i₃ i₄
    intro x
    change competitor x * gain x ≤ sel x * gain x
    rw [saturate]
    rcases le_total 0 (gain x) with hx | hx
    · rw [max_eq_left hx]
      exact mul_le_of_le_one_left hx (bounds x).2
    · rw [max_eq_right hx]
      exact mul_nonpos_of_nonneg_of_nonpos (bounds x).1 hx
  rw [integral_add i₂ i₄] at bench
  rw [integral_add i₁ i₃] at matchBudget
  constructor
  · rw [← funext saturate]
    linarith
  · linarith

theorem recover (z : ℝ → ℝ) (l u : ℝ) (order : l ≤ u)
    (h : ContinuousOn z (Set.Icc l u))
    (a : z l ≤ 0) (b : 0 ≤ z u) :
    ∃ w ∈ Set.Icc l u, z w = 0 :=
  intermediate_value_Icc order h ⟨a,b⟩

#print axioms sharp
#print axioms recover
end Bang
namespace Bang
theorem waveLoss (k f L m : ℝ) (hn : 0 ≤ f) (hp : f ≤ 1)
    (hk : 0 ≤ k) (hm : 0 ≤ m) :
    ((if 0 < L then (1:ℝ) else 0)-f) * k ≤
    m * (((if 0 < L then (1:ℝ) else 0)-f) * L) +
    (if 0 < L then max (k-m*L) 0 else 0) := by
  by_cases h : 0 < L
  · simp only [if_pos h]
    have e : (1-f)*(k-m*L) ≤ max (k-m*L) 0 := by
      rcases le_total 0 (k-m*L) with hx|hx
      · rw [max_eq_left hx]
        exact mul_le_of_le_one_left hx (by linarith)
      · rw [max_eq_right hx]
        exact mul_nonpos_of_nonneg_of_nonpos (by linarith) hx
    linarith
  · simp only [if_neg h,zero_sub,add_zero]
    exact le_trans (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hn) hk)
      (mul_nonneg hm (mul_nonneg_of_nonpos_of_nonpos (neg_nonpos.mpr hn) (le_of_not_gt h)))

theorem chord (a b t y : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1)
    (ha : 0 < a) (hb : 0 < b) (h : (1-t)*a+t*b ≤ y) : 0 < y := by
  rcases lt_or_eq_of_le hu with hx|hx
  · exact lt_of_lt_of_le (add_pos_of_pos_of_nonneg
      (mul_pos (sub_pos.mpr hx) ha) (mul_nonneg ht hb.le)) h
  · subst t
    simp at h
    exact hb.trans_le h
#print axioms waveLoss
#print axioms chord
end Bang
