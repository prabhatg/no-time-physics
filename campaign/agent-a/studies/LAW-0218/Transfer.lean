import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology Real
namespace Transfer

-- One angular-integrated null sheet. Upper time cut R tends to infinity.
theorem radial (k R : ℝ) (hk : 0 < k) :
    (∫ t in (0:ℝ)..R, t * exp (-(k*t))) =
      (1 - ((k*R)*exp (-(k*R)) + exp (-(k*R)))) / k^2 := by
  let F := fun t : ℝ => -(k*t+1)*exp (-(k*t))/k^2
  have h : ∀ x ∈ Set.uIcc (0:ℝ) R,
      HasDerivAt F (x * exp (-(k*x))) x := by
    intro x _
    have hd := (hasDerivAt_id' x).const_mul k
    have e := (((hd.add_const 1).neg.mul hd.neg.exp).div_const (k^2))
    convert e using 1
    field_simp
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt h (by apply Continuous.intervalIntegrable;fun_prop)]
  simp [F]
  ring

theorem single (k : ℝ) (hk : 0 < k) :
    Tendsto (fun R => ∫ t in (0:ℝ)..R, t * exp (-(k*t))) atTop (𝓝 (1/k^2)) := by
  have h : Tendsto (fun R : ℝ => k*R) atTop atTop := tendsto_id.const_mul_atTop hk
  have a := ((tendsto_pow_mul_exp_neg_atTop_nhds_zero 1).add
    tendsto_exp_neg_atTop_nhds_zero).comp h
  have b := (a.const_sub 1).div_const (k^2)
  simp only [Function.comp_def, pow_one, add_zero, sub_zero] at b
  simpa only [radial _ _ hk] using b

variable {X : Type*} [MeasurableSpace X] [AddCommMonoid X] [MeasurableAdd₂ X]
noncomputable def step (μ ν : Measure X) := (μ.prod ν).map (fun p => p.1 + p.2)
noncomputable def lap (t : X → ℝ) (k : ℝ) (μ : Measure X) := ∫ x, exp (-(k*t x)) ∂μ

theorem convolution (t : X → ℝ) (h : Measurable t)
    (a : ∀ x y, t (x+y) = t x + t y) (k : ℝ)
    (μ ν : Measure X) [SFinite μ] [SFinite ν] :
    lap t k (step μ ν) = lap t k μ * lap t k ν := by
  unfold lap step
  rw [integral_map measurable_add.aemeasurable
    (show Measurable (fun x => exp (-(k*t x))) from by fun_prop).aestronglyMeasurable]
  simp only [a, mul_add, neg_add, exp_add]
  exact integral_prod_mul (fun x => exp (-(k*t x))) (fun x => exp (-(k*t x)))

theorem hops (t : X → ℝ) (h : Measurable t)
    (a : ∀ x y, t (x+y) = t x + t y) (k : ℝ)
    (m : ℕ → Measure X) (finite : ∀ i, SFinite (m i))
    (base : lap t k (m 0) = 1/k^2)
    (next : ∀ i, m (i+1) = step (m i) (m 0)) (n : ℕ) :
    lap t k (m n) = (1/k^2)^(n+1) := by
  induction n with
  | zero => simpa using base
  | succ n ih =>
    letI := finite n
    letI := finite 0
    rw [next, convolution t h a, ih, base, pow_succ _ (n+1)]
#print axioms radial
#print axioms single
#print axioms convolution
#print axioms hops
end Transfer
