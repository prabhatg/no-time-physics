import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real Filter Topology
namespace Repair
-- Free Bessel series after the substitution m=t+a z. The derivative
-- of the mass derivative in sigma is -F/4 at all coefficients.
theorem bessel (m : ℝ) (k : ℕ) :
    ((k:ℝ)+1)*((k:ℝ)+2)*((-1:ℝ)^(k+1)*m^(k+1) /
      (4^(k+1)*(k+1).factorial*(k+2).factorial)) =
    -((-1:ℝ)^k*m^(k+1)/(4^k*k.factorial*(k+1).factorial))/4 := by
  rw [Nat.factorial_succ (k+1),Nat.factorial_succ k,pow_succ 4,pow_succ (-1:ℝ)]
  push_cast
  field_simp
  ring

theorem residual (t a z F Fm Fmm Fsm wave : ℝ)
    (h : wave + (t+a*z)*F = 0) (d : 4*Fsm = -F) :
    wave + (t+3*a*z)*F + 8*z*a*Fsm - 4*a*Fm - 4*z*a^2*Fmm =
    -4*a*(Fm+a*z*Fmm) := by
  have e := congrArg (fun x : ℝ => 2*z*a*x) d
  dsimp at e
  linarith

theorem tail (a : ℝ) (ha : 0<a) :
    Tendsto (fun R => ∫ x in (0:ℝ)..R, exp (-(a*x))) atTop (𝓝 (1/a)) := by
  have h : ∀ R : ℝ, (∫ x in (0:ℝ)..R, exp (-(a*x))) = (1-exp (-(a*R)))/a := by
    intro R
    have d : ∀ x ∈ Set.uIcc (0:ℝ) R, HasDerivAt (fun y => -exp (-(a*y))/a)
        (exp (-(a*x))) x := by
      intro x _
      convert (((hasDerivAt_id' x).const_mul a).neg.exp.neg.div_const a) using 1
      field_simp
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d (by apply Continuous.intervalIntegrable;fun_prop)]
    simp; ring
  have t := tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop ha)
  simpa only [h, sub_zero, Function.comp_def, id_eq] using (t.const_sub 1).div_const a

theorem integrate (f : ℝ → ℝ) (a b w : ℝ) (ha : 0<a) (hb : 0<b)
    (hf : Continuous f) (lo : ∀ x, 0≤x → exp (-(a*x)) ≤ f x)
    (conv : Tendsto (fun R => ∫ x in (0:ℝ)..R, f x) atTop (𝓝 w))
    (hi : ∀ R : ℝ, 2≤R → (∫ x in (0:ℝ)..R, f x) ≤
        2*(∫ x in (0:ℝ)..R, exp (-(b*x)))) (bal : a ≤ 2*b) :
    1 ≤ a*w ∧ a*w ≤ 4 := by
  constructor
  · rw [mul_comm, ←div_le_iff₀ ha]
    apply le_of_tendsto_of_tendsto (tail a ha) conv
    filter_upwards [eventually_ge_atTop 0] with R hR
    exact intervalIntegral.integral_mono_on hR
      (by apply Continuous.intervalIntegrable;fun_prop) (hf.intervalIntegrable 0 R)
      (fun x h => lo x h.1)
  · have p := le_of_tendsto_of_tendsto conv ((tail b hb).const_mul 2)
      (eventually_atTop.2 ⟨2, hi⟩)
    calc
      a*w ≤ a*(2*(1/b)) := mul_le_mul_of_nonneg_left p ha.le
      _ ≤ 4 := by field_simp; rw [div_le_iff₀ hb]; linarith

-- Poisson exponential series controls the square of the absolute path sum.
theorem poisson (v c : ℝ) :
    HasSum (fun n : ℕ => exp (-v) * (v^n/n.factorial) * (c^n)^2)
      (exp (v*(c^2-1))) := by
  have S := NormedSpace.expSeries_div_hasSum_exp ℝ (v*c^2)
  rw [← Real.exp_eq_exp_ℝ] at S
  have s := S.mul_left (exp (-v))
  rw [← exp_add, show -v+v*c^2=v*(c^2-1) by ring] at s
  apply s.congr_fun
  intro n
  rw [mul_pow,← pow_mul, Nat.mul_comm n 2, pow_mul]
  ring
#print axioms bessel
#print axioms residual
#print axioms tail
#print axioms integrate
#print axioms poisson
end Repair
