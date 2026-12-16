import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Cov
noncomputable section

theorem odd (T : ℝ) :
    (∫ u in (0:ℝ)..T, (1-u)*Real.exp (-(2/3)*u)) =
      (3/2*T+3/4)*Real.exp (-(2/3)*T)-3/4 := by
  let g := fun u : ℝ => (3/2*u+3/4)*Real.exp (-(2/3)*u)
  have d : ∀ u : ℝ, HasDerivAt g ((1-u)*Real.exp (-(2/3)*u)) u := by
    intro u
    have h := ((((hasDerivAt_id' u).const_mul (3/2)).add_const (3/4)).mul
      (((hasDerivAt_id' u).const_mul (-(2/3))).exp))
    convert h using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => d u)]
  · simp [g]
  exact (show Continuous (fun u : ℝ => (1-u)*Real.exp (-(2/3)*u)) from
    (continuous_const.sub continuous_id).mul (Real.continuous_exp.comp
      (continuous_const.mul continuous_id))).intervalIntegrable _ _

variable {Ω : Type*} [MeasurableSpace Ω]
-- V_i = normalized shot noise + (possibly signed) excess response, divided by
-- a growing scale. Its limit must be nonnegative.
theorem necessary (μ : Measure Ω) (F : ℕ → Ω → ℝ) (w : Ω → ℝ) (c : ℝ)
    (b : Ω → ℝ) (ib : Integrable b μ)
    (meas : ∀ i, AEStronglyMeasurable (F i) μ)
    (cap : ∀ i, ∀ᵐ x ∂μ, ‖F i x‖ ≤ b x)
    (lim : ∀ᵐ x ∂μ, Tendsto (fun i => F i x) atTop (𝓝 (c*w x)))
    (s : ℕ → ℝ) (hs : Tendsto s atTop (𝓝 0))
    (pos : ∀ i, 0 ≤ s i + ∫ x, F i x ∂μ) :
    0 ≤ c * ∫ x, w x ∂μ := by
  have h := tendsto_integral_of_dominated_convergence b meas ib cap lim
  rw [integral_const_mul] at h
  have t := hs.add h
  rw [zero_add] at t
  exact ge_of_tendsto t (Eventually.of_forall pos)

-- Test a nonnegative window and an odd time-weighted window at coarse scales.
theorem screen (M : ℝ) (even : 0 ≤ (4*Real.pi)*M) (oddTest : 0 ≤ (-3*Real.pi)*M) :
    M=0 := by
  have hp := Real.pi_pos
  have hh : Real.pi*M=0 := by linarith
  exact (mul_eq_zero.mp hh).resolve_left hp.ne'

theorem moment (M : ℝ) (nextOrder : 0 ≤ (-2*Real.pi)*M) : M ≤ 0 := by
  have hp := Real.pi_pos
  by_contra! h
  linarith [mul_pos hp h]

-- Test all Fourier-space probes after bounding the compensated multiplier.
theorem sufficient (μ : Measure Ω) (u S : Ω → ℝ) (c : ℝ)
    (lower : ∀ᵐ x ∂μ, c ≤ S x) (weights : ∀ᵐ x ∂μ, 0 ≤ u x)
    (iu : Integrable u μ) (iv : Integrable (fun x => S x*u x) μ) :
    c*(∫ x, u x ∂μ) ≤ ∫ x, S x*u x ∂μ := by
  rw [← integral_const_mul]
  apply integral_mono_ae (iu.const_mul c) iv
  filter_upwards [lower, weights] with x hx hu
  exact mul_le_mul_of_nonneg_right hx hu
#print axioms odd
#print axioms necessary
#print axioms screen
#print axioms moment
#print axioms sufficient
end
end Cov

namespace Cov
-- The dimensionless cylinder test. x = T/R, z = πdG/n, v = πnG².
theorem cylinder (z v : ℝ)
    (oddTest : 0 ≤ 1 + z*(2/3)^2*(-(2/3)^3/16 + 3*(2/3)/8 - 1/3))
    (flatTest : 0 ≤ 1 + z*(7/30) - v/6) :
    z ≤ 243/11 ∧ v ≤ 6*(1 + (7/30)*(243/11)) := by
  constructor <;> linarith

theorem cylinderMean :
    (∫ u in (0:ℝ)..2, u*(1-u/2)*(1-3*u/4+u^3/16)) = 7/30 := by
  let g := fun u : ℝ => u^2/2-5*u^3/12+3*u^4/32+u^5/80-u^6/192
  have d : ∀ u : ℝ, HasDerivAt g (u*(1-u/2)*(1-3*u/4+u^3/16)) u := by
    intro u
    have h := hasDerivAt_id' u
    have hh := (((((h.pow 2).div_const 2).sub (((h.pow 3).const_mul 5).div_const 12)).add
      (((h.pow 4).const_mul 3).div_const 32)).add ((h.pow 5).div_const 80)).sub
      ((h.pow 6).div_const 192)
    convert hh using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun u _ => d u)]
  · norm_num [g]
  exact (show Continuous (fun u : ℝ => u*(1-u/2)*(1-3*u/4+u^3/16)) from
    (continuous_id.mul (continuous_const.sub (continuous_id.div_const 2))).mul
    ((continuous_const.sub ((continuous_const.mul continuous_id).div_const 4)).add
       ((continuous_id.pow 3).div_const 16))).intervalIntegrable _ _
#print axioms cylinder
#print axioms cylinderMean
end Cov
