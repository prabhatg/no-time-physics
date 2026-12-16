import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Real Filter Topology
namespace Landau

-- Bare first excited Wilson eigenvalue after rescaling y = b s.
noncomputable def ground (x y : ℝ) := exp (-(x*y))/(1+y)
noncomputable def excited (x y : ℝ) := exp (-(x*y))*(1-y)/(1+y)^2

theorem primitive (x R : ℝ) (hr : 0 ≤ R) :
    (∫ y in (0:ℝ)..R, excited x y) =
    2*(1-ground x R) - (1+2*x)*(∫ y in (0:ℝ)..R, ground x y) := by
  have p : ∀ y ∈ Set.uIcc (0:ℝ) R, 0 < 1+y := by
    intro y hy
    rw [Set.uIcc_of_le hr] at hy
    linarith [hy.1]
  have d : ∀ y ∈ Set.uIcc (0:ℝ) R, HasDerivAt (fun y => -2*ground x y)
      (excited x y + (1+2*x)*ground x y) y := by
    intro y hy
    have hp := p y hy
    have g := ((((hasDerivAt_id' y).const_mul x).neg.exp).div
      ((hasDerivAt_id' y).const_add 1) hp.ne').const_mul (-2)
    unfold ground excited
    convert g using 1
    field_simp
    ring
  have c : ContinuousOn (ground x) (Set.uIcc (0:ℝ) R) := by
    unfold ground
    refine ContinuousOn.div ?_ ?_ ?_
    · fun_prop
    · fun_prop
    · exact fun y h => (p y h).ne'
  have e : ContinuousOn (excited x) (Set.uIcc (0:ℝ) R) := by
    unfold excited
    refine ContinuousOn.div ?_ ?_ ?_
    · fun_prop
    · fun_prop
    · exact fun y h => pow_ne_zero 2 (p y h).ne'
  have i := e.intervalIntegrable (μ:=MeasureTheory.volume)
  have j := (c.intervalIntegrable (μ:=MeasureTheory.volume)).const_mul (1+2*x)
  have f := intervalIntegral.integral_eq_sub_of_hasDerivAt d (i.add j)
  rw [intervalIntegral.integral_add i j, intervalIntegral.integral_const_mul] at f
  have z : ground x 0 = 1 := by simp [ground]
  rw [z] at f
  linarith

theorem decay (x : ℝ) (hx : 0<x) :
    Tendsto (ground x) atTop (𝓝 0) := by
  have t : Tendsto (fun y : ℝ => 1+y) atTop atTop := by
    apply tendsto_atTop_mono _ tendsto_id
    intro y; simp
  have lim := (tendsto_const_nhds (x:=(1:ℝ))).div_atTop t
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
    tendsto_const_nhds lim ?_ ?_
  · filter_upwards [eventually_ge_atTop 0] with y hy
    unfold ground; positivity
  · filter_upwards [eventually_ge_atTop 0] with y hy
    exact div_le_div_of_nonneg_right (exp_le_one_iff.mpr (neg_nonpos.mpr
      (mul_nonneg hx.le hy))) (by linarith)

theorem transform (x I : ℝ) (hx : 0<x)
    (h : Tendsto (fun R => ∫ y in (0:ℝ)..R, ground x y) atTop (𝓝 I)) :
    Tendsto (fun R => ∫ y in (0:ℝ)..R, excited x y) atTop
      (𝓝 (2-(1+2*x)*I)) := by
  have t := (((decay x hx).const_sub 1).const_mul 2).sub (h.const_mul (1+2*x))
  simp only [sub_zero,mul_one] at t
  apply t.congr'
  filter_upwards [eventually_ge_atTop 0] with R hR
  exact (primitive x R hR).symm

theorem wilson (t w : ℝ) (ht : 0≤t) (pos : 0<1+t*w) :
    w/(1+t*w) ≤ w := by
  rw [div_le_iff₀ pos]
  nlinarith [mul_nonneg ht (sq_nonneg w)]

theorem positive (k E a c : ℝ) (hk : 0<k) (hE : 0<E) (ha : 0≤a) (hc : 0≤c) :
    0 ≤ (a+c)*E/(k^2+E^2) := by positivity

theorem weak (u : ℝ) (hu : 0 ≤ u) :
    0 ≤ (1-3*u+5*u^2) - (1-u)/(1+u)^2 ∧
    (1-3*u+5*u^2) - (1-u)/(1+u)^2 ≤ 7*u^3 := by
  have p : 0 < (1+u)^2 := by positivity
  have id : (1-3*u+5*u^2) - (1-u)/(1+u)^2 = u^3*(7+5*u)/(1+u)^2 := by
    field_simp; ring
  rw [id]
  refine ⟨by positivity, (div_le_iff₀ p).mpr ?_⟩
  nlinarith [show 0 ≤ u^4 by positivity, show 0 ≤ u^5 by positivity]

theorem gdiff (u : ℝ) (hu : 0 ≤ u) : exp (-u) ≤ 1/(1+u) := by
  rw [exp_neg, ← one_div]
  exact one_div_le_one_div_of_le (by positivity) (by linarith [Real.add_one_le_exp u])

#print axioms primitive
#print axioms decay
#print axioms transform
#print axioms wilson
#print axioms positive
#print axioms weak
#print axioms gdiff
end Landau
