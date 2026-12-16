import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open MeasureTheory Filter Topology
namespace Hops

-- ν is the positive finite measure dν = t² dμ.
theorem telescoping (Q x : ℝ) (hq : 0 < Q) (hx : 0 ≤ x) (n : ℕ) :
    1/(Q+x) - (∑ k ∈ Finset.range n, (-1:ℝ)^k * x^k/Q^(k+1)) =
    (-1:ℝ)^n * ((x/Q)^n / (Q+x)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ← sub_sub, ih, pow_succ, pow_succ, pow_succ, div_pow]
    field_simp
    ring

variable {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [IsFiniteMeasure ν]
    (t : Ω → ℝ) (mt : Measurable t) {Q U : ℝ} (ht : ∀ x, 0 ≤ t x)
    (hu : ∀ x, t x ≤ U) (hU : 0 ≤ U) (hq : 0 < Q)

noncomputable def residual (Q y : ℝ) (n : ℕ) := (y/Q)^n / (Q+y)
noncomputable def J (Q : ℝ) := ∫ x, 1/(Q+t x) ∂ν
noncomputable def M (k : ℕ) := ∫ x, (t x)^k ∂ν
noncomputable def series (Q : ℝ) (n : ℕ) :=
  ∑ k ∈ Finset.range n, (-1:ℝ)^k * M ν t k/Q^(k+1)

include ht hu mt in
theorem momentInt (n : ℕ) : Integrable (fun x => (t x)^n) ν := by
  refine (integrable_const (μ:=ν) (U^n)).mono' (by apply Measurable.aestronglyMeasurable; fun_prop) ?_
  filter_upwards with x
  rw [Real.norm_of_nonneg (pow_nonneg (ht x) n)]
  exact pow_le_pow_left₀ (ht x) (hu x) n

include ht hu mt hq in
theorem remInt (n : ℕ) : Integrable (fun x => residual Q (t x) n) ν := by
  have i := (momentInt ν t mt ht hu n).div_const (Q^(n+1))
  unfold residual
  refine i.mono' (by apply Measurable.aestronglyMeasurable; fun_prop) ?_
  filter_upwards with x
  have h := ht x
  rw [Real.norm_of_nonneg (by positivity), div_pow, div_div]
  rw [pow_succ]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) (by gcongr; linarith)

include ht hu mt hq in
theorem expansion (n : ℕ) :
    J ν t Q - series ν t Q n = (-1:ℝ)^n * ∫ x, residual Q (t x) n ∂ν := by
  let f := fun k : ℕ => fun x => (-1:ℝ)^k * (t x)^k/Q^(k+1)
  have i (k : ℕ) (_ : k ∈ Finset.range n) : Integrable (f k) ν :=
    ((momentInt ν t mt ht hu k).const_mul _).div_const _
  have ih : Integrable (fun x => 1/(Q+t x)) ν := by
    simpa [residual] using remInt ν t mt ht hu hq 0
  have ex := integral_congr_ae (μ:=ν) (Filter.Eventually.of_forall (fun x =>
    telescoping Q (t x) hq (ht x) n))
  rw [integral_sub ih (integrable_finset_sum _ i), integral_finset_sum _ i,
    integral_const_mul] at ex
  simpa [f, integral_div, integral_const_mul, J, series, M, residual] using ex

include ht hu mt hq in
theorem bound (n : ℕ) :
    |J ν t Q - series ν t Q n| ≤ M ν t n / Q^(n+1) := by
  rw [expansion ν t mt ht hu hq, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
  have pos : 0 ≤ ∫ x, residual Q (t x) n ∂ν := by
    apply integral_nonneg
    intro x
    have hx := ht x
    change 0 ≤ (t x / Q)^n / (Q+t x)
    positivity
  rw [abs_of_nonneg pos]
  unfold M
  rw [← integral_div]
  refine integral_mono (remInt ν t mt ht hu hq n) ((momentInt ν t mt ht hu n).div_const _) ?_
  intro x
  have h := ht x
  change (t x / Q)^n / (Q+t x) ≤ t x^n / Q^(n+1)
  rw [div_pow, div_div, pow_succ]
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) (by gcongr; linarith)

include ht hu mt hU hq in
theorem converges (top : U < Q) :
    Tendsto (series ν t Q) atTop (𝓝 (J ν t Q)) := by
  have lim := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (show 0 ≤ U/Q by positivity) ((div_lt_one hq).mpr top)).const_mul (ν.real Set.univ / Q)
  rw [mul_zero] at lim
  rw [tendsto_iff_dist_tendsto_zero]
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds lim
    (fun _ => dist_nonneg) ?_
  intro n
  dsimp only
  rw [dist_comm, Real.dist_eq]
  apply le_trans (bound ν t mt ht hu hq n)
  have c := integral_mono (momentInt ν t mt ht hu n) (integrable_const (U^n))
    (show (fun x => t x^n) ≤ (fun _ => U^n) from fun x =>
      pow_le_pow_left₀ (ht x) (hu x) n)
  rw [integral_const, smul_eq_mul] at c
  apply le_trans (div_le_div_of_nonneg_right c (show 0 ≤ Q^(n+1) by positivity))
  rw [pow_succ, div_pow]
  apply le_of_eq
  field_simp
  exact Or.inl (mul_comm _ _)

#print axioms expansion
#print axioms bound
#print axioms converges
-- Hermite lower support polynomial agrees with the transfer at both roots.
theorem twoPoles (q x b c : ℝ) (hq' : 0 < q) (hx : 0 ≤ x)
    (hb : 0 < b) (hc : 0 < c) :
    1/(q+x) - (q+b-x)*(q^2+b*q+2*c+x^2-b*x)/(q^2+b*q+c)^2 =
    (x^2-b*x+c)^2/((q+x)*(q^2+b*q+c)^2) := by
  field_simp
  ring

-- Monotonicity test for Q times the response at positive Q.
include ht hu mt in
theorem increasing (a b : ℝ) (ha : 0 < a) (hb : a ≤ b) :
    a * J ν t a ≤ b * J ν t b := by
  have hp := lt_of_lt_of_le ha hb
  have i (q : ℝ) (p : 0 < q) : Integrable (fun x => 1/(q+t x)) ν := by
    simpa [residual] using remInt ν t mt ht hu p 0
  unfold J
  rw [← integral_const_mul, ← integral_const_mul]
  refine integral_mono ((i a ha).const_mul a) ((i b hp).const_mul b) ?_
  intro x
  have hx := ht x
  change a * (1/(a+t x)) ≤ b * (1/(b+t x))
  field_simp
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith
#print axioms twoPoles
#print axioms increasing
end Hops
