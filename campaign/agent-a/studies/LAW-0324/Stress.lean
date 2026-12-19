import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Finset Filter Topology
namespace Stress
theorem powers (n : ℕ) :
    (∑ i ∈ range n,(i:ℝ)^2)=n*(n-1:ℝ)*(2*n-1)/6 ∧
    (∑ i ∈ range n,(i:ℝ)^4)=n*(n-1:ℝ)*(2*n-1)*(3*(n:ℝ)^2-3*n-1)/30 := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [sum_range_succ,sum_range_succ,ih.1,ih.2,Nat.cast_succ]
    constructor <;> ring

theorem charge (n : ℕ) (h : 0 < (n:ℝ)) :
    (∑ i ∈ range n, 3/2*(1-((i:ℝ)/n)^2))/n =
      1+3/4*(1/(n:ℝ))-1/4*(1/(n:ℝ))^2 := by
  simp_rw [div_pow,← mul_sum,sum_sub_distrib,div_eq_mul_inv,← sum_mul,(powers n).1]
  simp only [sum_const,card_range,nsmul_eq_mul]
  field_simp
  ring

theorem moment (n : ℕ) (h : 0 < (n:ℝ)) :
    (∑ i ∈ range n, 3/8*(1-((i:ℝ)/n)^2)^2)/n =
      1/5+3/16*(1/(n:ℝ))-1/80*(1/(n:ℝ))^4 := by
  have f (i : ℕ) : (1-((i:ℝ)/n)^2)^2=1-2*((i:ℝ)^2/n^2)+(i:ℝ)^4/n^4 := by ring
  simp_rw [f,← mul_sum,sum_add_distrib,sum_sub_distrib,← mul_sum,div_eq_mul_inv,← sum_mul,(powers n).1,(powers n).2]
  simp only [sum_const,card_range,nsmul_eq_mul]
  field_simp
  ring

theorem limits :
    Tendsto (fun n : ℕ => (∑ i ∈ range n, 3/2*(1-((i:ℝ)/n)^2))/(n:ℝ)) atTop (𝓝 1) ∧
    Tendsto (fun n : ℕ => (∑ i ∈ range n, 3/8*(1-((i:ℝ)/n)^2)^2)/(n:ℝ)) atTop (𝓝 (1/5)) := by
  have h := tendsto_one_div_atTop_nhds_zero_nat
  constructor
  · have a := ((tendsto_const_nhds (x:=(1:ℝ))).add (h.const_mul (3/4))).sub ((h.pow 2).const_mul (1/4))
    norm_num at a
    apply a.congr'
    filter_upwards [eventually_gt_atTop 0] with n hn
    simpa only [one_div,inv_pow] using (charge n (by exact_mod_cast hn)).symm
  · have a := ((tendsto_const_nhds (x:=(1/5:ℝ))).add (h.const_mul (3/16))).sub ((h.pow 4).const_mul (1/80))
    norm_num at a
    apply a.congr'
    filter_upwards [eventually_gt_atTop 0] with n hn
    simpa only [one_div,inv_pow] using (moment n (by exact_mod_cast hn)).symm
theorem spectral (v m : ℝ) (hm : 0 < m) (hv : 0 < v) (ht : 0 < 1-v^2) :
    let s := 4*m^2/(1-v^2)
    12*(m^4/(s*v))*(8*m^2*v/(1-v^2)^2)/s^2 = 3/2*(1-v^2) := by
  dsimp
  field_simp
  ring

theorem bounds (u z : ℝ) (hu : 0 ≤ u) (h : u ≤ 1) (hz : 0 ≤ z) :
    (3/8*u^2*z)/(1+z/4) ≤ 3/2*u*(z*u/(4+z*u)) ∧
    3/2*u*(z*u/(4+z*u)) ≤ 3/8*u^2*z := by
  constructor
  · field_simp
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith only [mul_nonneg (mul_nonneg (sq_nonneg u) (sq_nonneg z)) (sub_nonneg.mpr h)]
  · field_simp
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith only [mul_nonneg (pow_nonneg hu 3) (sq_nonneg z)]

theorem contact (s q : ℝ) (hs : 0<s) (hq : 0<q) :
    1/(s+q)-1/s+q/s^2 = q^2/(s^2*(s+q)) := by
  field_simp
  ring

theorem source (E p m a b : ℝ) (mass : E^2-p^2=m^2) :
    (E^2-p^2)*a^2+b^2=m^2*a^2+b^2 := by rw [mass]

theorem ward (E k g : ℝ) :
    E*(k^2*g)-k*(E*k*g)=0 ∧ E*(E*k*g)-k*(E^2*g)=0 := by
  constructor <;> ring

theorem quench (x y b r : ℝ) (hx : 0<x) (hy : 0<y) (sw : y^2=x^2+2*b) :
    b*(1/(2*x)-((1-r)/(2*x)+x*r/(2*y^2)))=x*(b^2*r/(x^2*y^2)) := by
  field_simp
  rw [sw]
  ring
end Stress
#print axioms Stress.charge
#print axioms Stress.moment
#print axioms Stress.spectral
#print axioms Stress.bounds
#print axioms Stress.contact
#print axioms Stress.source
#print axioms Stress.ward
#print axioms Stress.quench
#print axioms Stress.limits
#print axioms Stress.powers
