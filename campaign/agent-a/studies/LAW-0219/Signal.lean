import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology
namespace Signal

noncomputable def tail (x : ℝ) := exp (-x) * (1+x+x^2/2+x^3/6)

theorem finite (l h : ℝ) :
    (∫ x in l..h, x^3*exp (-x)/6) = tail l - tail h := by
  have d : ∀ x ∈ Set.uIcc l h, HasDerivAt (fun x => -tail x) (x^3*exp (-x)/6) x := by
    intro x _
    have p := hasDerivAt_id' x
    have g := ((p.neg.exp).mul ((((p.const_add 1).add
      ((p.pow 2).div_const 2))).add ((p.pow 3).div_const 6))).neg
    unfold tail
    convert g using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d (by apply Continuous.intervalIntegrable; fun_prop)]
  ring

theorem infinite (l : ℝ) :
    Tendsto (fun h => ∫ x in l..h, x^3*exp (-x)/6) atTop (𝓝 (tail l)) := by
  have f := (((tendsto_pow_mul_exp_neg_atTop_nhds_zero 0).add
    (tendsto_pow_mul_exp_neg_atTop_nhds_zero 1)).add
    ((tendsto_pow_mul_exp_neg_atTop_nhds_zero 2).div_const 2)).add
    ((tendsto_pow_mul_exp_neg_atTop_nhds_zero 3).div_const 6)
  have g := f.const_sub (tail l)
  simp only [zero_div, add_zero, sub_zero] at g
  apply g.congr'
  filter_upwards with x
  rw [finite]
  unfold tail
  ring

theorem short (u : ℝ) :
    (∫ v in (1:ℝ)..2, (u*v-1/16)) = 3*u/2-1/16 := by
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
    intervalIntegrable_const, intervalIntegral.integral_const_mul, integral_id, intervalIntegral.integral_const]
  simp; ring

theorem mass : (∫ u in (1:ℝ)..2, ∫ v in (1:ℝ)..2, (u*v-1/16)) = 35/16 := by
  simp_rw [short, div_eq_mul_inv]
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
    intervalIntegrable_const, intervalIntegral.integral_mul_const, intervalIntegral.integral_const_mul,
    integral_id, intervalIntegral.integral_const]
  norm_num

theorem cost (M N Q V C : ℝ) (hQ : 0 < Q) (hv : 0 ≤ V)
    (h : M^2 ≤ N*V) (b : Q^3*N ≤ C) : Q^3*M^2 ≤ C*V := by
  exact (mul_le_mul_of_nonneg_left h (pow_nonneg hQ.le 3)).trans
    (by rw [←mul_assoc]; exact mul_le_mul_of_nonneg_right b hv)

theorem peak (g p s C : ℝ) (hg : 0≤g) (hs : 0<s)
    (h : s/8≤g*p) (hc : p≤C*s^2) : 1 ≤ 8*g*C*s := by
  apply le_of_mul_le_mul_left _ hs
  nlinarith [mul_le_mul_of_nonneg_left hc hg]
#print axioms finite
#print axioms infinite
#print axioms short
#print axioms mass
#print axioms cost
#print axioms peak
end Signal
