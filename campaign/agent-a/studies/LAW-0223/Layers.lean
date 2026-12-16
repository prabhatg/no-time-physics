import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory Set
namespace Layers

-- nth coefficients after cancelling E Z^(2n) and rate^n. The constant
-- and linear test vanish in these four rows.
theorem independent (a b c d : ℝ)
    (r2 : a/2-b+c/2=0)
    (r3 : -a/6+b/2-c/2+d/6=0)
    (r4 : a/24-b/6+c/4-d/6=0)
    (r5 : -a/120+b/24-c/12+d/12=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  refine ⟨by linarith,by linarith,by linarith,by linarith⟩

-- Direct control of the Volterra term. A finite leading endpoint jet cannot
-- cancel against the remaining, one-power-smaller integral.
theorem remainder (t M : ℝ) (_h : 0<t) (u : t<1) (_p : 0<M)
    (r : ℝ → ℝ) (i : IntervalIntegrable r volume t 1)
    (k : ℕ) (z : ∀ x ∈ Icc t 1, |r x| ≤ M*(1-t)^k) :
    |∫ x in t..1, (x-t)*r x| ≤ M*(1-t)^k*(1-t)^2 := by
  have m : IntervalIntegrable (fun x => (x-t)*r x) volume t 1 :=
    i.continuousOn_mul ((continuous_id.sub continuous_const).continuousOn)
  have a : |∫ x in t..1, (x-t)*r x| ≤ ∫ x in t..1, |(x-t)*r x| := by
    simpa only [Real.norm_eq_abs] using
      (intervalIntegral.norm_integral_le_integral_norm u.le (f:=fun x => (x-t)*r x) (μ:=volume))
  refine a.trans ?_
  have b : (∫ _ in t..1, (1-t)*(M*(1-t)^k)) = M*(1-t)^k*(1-t)^2 := by
    rw [intervalIntegral.integral_const,smul_eq_mul]
    ring
  rw [← b]
  apply intervalIntegral.integral_mono_on u.le m.abs intervalIntegrable_const
  intro x hx
  rw [abs_mul,abs_of_nonneg (sub_nonneg.mpr hx.1)]
  exact mul_le_mul (sub_le_sub_right hx.2 _) (z x hx) (abs_nonneg _) (by linarith)

theorem separation (t M c f v : ℝ) (k : ℕ) (ht : t<1)
    (small : M*(1-t)<c) (lead : c*(1-t)^k ≤ |f|)
    (res : |v| ≤ M*(1-t)^k*(1-t)^2) :
    (1-t)*f+v ≠ 0 := by
  intro e
  have g := congrArg abs (eq_neg_of_add_eq_zero_left e)
  rw [abs_mul,abs_of_pos (sub_pos.mpr ht),abs_neg] at g
  have p := sub_pos.mpr ht
  have a := mul_lt_mul_of_pos_right small (show 0<(1-t)^k*(1-t) by positivity)
  linarith [mul_le_mul_of_nonneg_left lead p.le]

-- If history weights are changed by a compact direction invisible to
-- five linearized constraints, opposite amplitudes have identical means.
theorem projected {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (p q K : Ω → ℝ)
    (i : Integrable (fun x => p x*K x) μ) (j : Integrable (fun x => q x*K x) μ)
    (z : ∫ x, q x*K x ∂μ = 0) :
    (∫ x, (p x+q x)*K x ∂μ) = ∫ x, (p x-q x)*K x ∂μ := by
  simp only [add_mul, sub_mul, integral_add i j, integral_sub i j, z, add_zero, sub_zero]

-- Continuum constraint for each tipping event, in terms of normalized
-- incomplete moments m₁=6∫t h, m₂=6∫t² h.
theorem coordinate (x v m n : ℝ) (hx : 0<x)
    (f g : ℝ → ℝ) (_a : f x=m) (b : g x=n)
    (c : HasDerivAt f (6*x*v) x) (d : HasDerivAt g (6*x^2*v) x) :
    HasDerivAt (fun t => f t-g t/t) (n/x^2) x ∧
    m-n-(m-n/x) = x*(1-x)*(n/x^2) := by
  constructor
  · convert c.sub (d.div (hasDerivAt_id' x) hx.ne') using 1
    rw [b]
    field_simp
    ring
  · field_simp
    ring
#print axioms independent
#print axioms remainder
#print axioms separation
#print axioms projected
#print axioms coordinate
end Layers
