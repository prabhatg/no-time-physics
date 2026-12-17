import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Joint

-- Each side of the switching strip lies below one triangle.
theorem tent (V M x : ℝ) (hm : 0 < M) :
    2*(∫ t in (0:ℝ)..(V*|x|/M), (V*|x| - M*t)) = V^2*x^2/M := by
  rw [intervalIntegral.integral_sub, intervalIntegral.integral_const, intervalIntegral.integral_const_mul,
      integral_id, smul_eq_mul]
  · simp only [sub_zero, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow]
    field_simp
    rw [← sq_abs x]; ring
  all_goals apply Continuous.intervalIntegrable; fun_prop

-- delta=f-F, phi=gradient of constrained objective, e=kernel change minus αxt.
theorem switch (delta phi e l : ℝ) (sat : delta*phi=|delta| *|phi|)
    (cap : |delta| ≤ 1) (nonneg : 0 ≤ l) (loss : |e| - |phi| ≤ l) :
    -l ≤ delta*(phi+e) := by
  have h : -(|delta| *|e|) ≤ delta*e := by rw [← abs_mul];exact neg_abs_le _
  have i := mul_le_mul_of_nonneg_left loss (abs_nonneg delta)
  have j := mul_le_mul_of_nonneg_right cap nonneg
  nlinarith

-- Integration over all rows. H is the reference signal including the photon,
-- u is the zero-budget multiplier combination. t is the cost density.
theorem globalMin {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (v t u z : α → ℝ) (H H₀ x L a b c : ℝ)
    (iv : Integrable v μ) (it : Integrable t μ) (iu : Integrable u μ) (iz : Integrable z μ)
    (dom : ∀ᵐ i ∂μ, -z i ≤ v i + (L-a*x)*t i + u i)
    (budget : (∫ i, u i ∂μ)=0) (rate : (∫ i, t i ∂μ)=x)
    (loss : (∫ i, z i ∂μ) ≤ b*x^2)
    (curve : H₀ + L*x - c*x^2 ≤ H) :
    H₀ + (a-b-c)*x^2 ≤ H + ∫ i, v i ∂μ := by
  have j := it.const_mul (L-a*x)
  have h := integral_mono_ae iz.neg ((iv.add j).add iu) dom
  simp only [Pi.add_apply, Pi.neg_apply] at h
  rw [integral_neg, integral_add (show Integrable (fun i => v i + (L-a*x)*t i) μ from iv.add j) iu, integral_add iv j, integral_const_mul, budget, rate] at h
  linarith

theorem strict (x a b c : ℝ) (hx : x ≠ 0) (h : b+c<a) : 0 < (a-b-c)*x^2 :=
  mul_pos (by linarith) (sq_pos_of_ne_zero hx)

-- s D'/D lies in [0,1]. D'' nonpositive tightens the bound.
theorem curvature (v w : ℝ) (hw : w ≤ 0) : 2*v*(1-v)+w ≤ 1/2 := by
  nlinarith [sq_nonneg (v-1/2)]

#print axioms tent
#print axioms globalMin
#print axioms switch
end Joint
