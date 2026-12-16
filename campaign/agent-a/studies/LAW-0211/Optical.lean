import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Optical
-- A trial gauge direction with current cost x_i, overlap f_i.
theorem shared (ι : Type) [Fintype ι] (x f : ι → ℝ) (s : ℝ)
    (cost : 0 < ∑ i, x i * f i ^ 2) (pos : ∀ i, 0 ≤ x i)
    (cap : ∀ i, f i ^ 2 ≤ s * (∑ j, x j * f j ^ 2)) :
    1 ≤ s * ∑ i, x i := by
  let y := ∑ i, x i * f i ^ 2
  have h : y ≤ ∑ i, x i * (s*y) :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cap i) (pos i)
  rw [← Finset.sum_mul] at h
  apply le_of_mul_le_mul_right _ (show 0 < y from cost)
  linarith

-- Even switching the dominant species infinitely often cannot bound every scale average.
theorem average (ι : Type) [Fintype ι] (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (d : ι → ℝ → ℝ) (g : ∀ i, Integrable (d i) μ) (a : ℝ)
    (floor : ∀ᵐ p ∂μ, a ≤ ∑ i, d i p) :
    a ≤ ∑ i, ∫ p, d i p ∂μ := by
  have h := integral_mono_ae (integrable_const a) (integrable_finset_sum _ (fun i _ => g i)) floor
  rw [integral_finset_sum _ (fun i _ => g i)] at h
  simpa using h

theorem retention (r f : ℝ) (hf : 1 < r * f ^ 2)
    (h : 0 < f ^ 2) : 1 / f ^ 2 < r := (div_lt_iff₀ h).2 hf

theorem opticalAtom (c s f x : ℝ) (hc : 0<c) (hs : 0<s) (hf : 0<f)
    (zero : 1+c*s*x=0) : -x/f = 1/(c*s*f) ∧ 0 < -x/f := by
  have e : -x/f = 1/(c*s*f) := by
    field_simp
    nlinarith
  exact ⟨e,by rw [e]; positivity⟩

theorem budget (original loss bare atoms other : ℝ)
    (decomp : original = original - loss + bare + atoms + other)
    (h : 0 ≤ other) : bare + atoms ≤ loss := by linarith

theorem drift (W r δ : ℝ) (hr : 0<r) (hd : 0<δ) :
    r*(W+δ)>r*W := by nlinarith
#print axioms shared
#print axioms average
#print axioms opticalAtom
end Optical
