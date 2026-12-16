import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory
namespace Triple

theorem target (s K : ℝ) :
    (∫ v in (1:ℝ)..2, 1/v * (s/2)*(K*s/2) / 16) = K*s^2*log 2/64 := by
  rw [intervalIntegral.integral_div, intervalIntegral.integral_mul_const,
    intervalIntegral.integral_mul_const, integral_one_div_of_pos (by norm_num) (by norm_num),
    div_one]
  ring

-- Three successive increments. M dominates both preceding depths.
theorem overlap (u v w M L : ℝ) (hu : 0<u) (hv : 0≤v) (hw : 0≤w)
    (h : u≤M) (g : v≤M) (hL : 0≤L) (k : L≤1) :
    (1+L*v/u)*(1+L*w/M) ≤ 1+L*(v+2*w)/u := by
  have p := hu.trans_le h
  have f := mul_le_mul_of_nonneg_left h (show 0≤L*w by positivity)
  have e := mul_le_mul_of_nonneg_left ((mul_le_of_le_one_left hv k).trans g)
    (show 0≤L*w by positivity)
  field_simp
  rw [div_le_div_iff₀ (by positivity) hu]
  have aux := add_le_add f e
  have au := mul_le_mul_of_nonneg_right aux hu.le
  linarith

-- Sharp until constants. Use u≥c/H² and Hu≤HT separately.
theorem expand (Q K T u c : ℝ) (q : 0≤Q) (a : 0<u)
    (e : u≤T) (g : K/u≤c) (r : K≤1) :
    (1+Q*u^2)*(1+K/u) ≤ 1+c+Q*(T^2+T) := by
  have h : Q*u^2*(K/u) = Q*u*K := by field_simp; ring
  have j := mul_le_mul_of_nonneg_left (show u^2+u*K≤T^2+T by
    nlinarith [mul_le_of_le_one_right a.le r]) q
  linarith

theorem noise (H p K : ℝ) (h : 0<H) (l : 0<p) :
    (K*(H/p)^2)*(p^14*K^2/H^10)*(K/H^4) = K^4*(p/H)^12 := by
  field_simp
  ring

theorem decay (H p K : ℝ) (h : 0<H) (l : 0<p) (k : 0<K)
    (e : p^16≤H^13) (d : K^2≤H) :
    (K^4*(p/H)^12)^4 ≤ 1/H := by
  have a := pow_le_pow_left₀ (by positivity) d 8
  have b := pow_le_pow_left₀ (by positivity) e 3
  have t := mul_le_mul a b (by positivity) (by positivity)
  rw [mul_pow, div_pow, div_pow]
  field_simp
  rw [div_le_div_iff₀ (by positivity) h]
  linarith [mul_le_mul_of_nonneg_right t h.le]

theorem sum {q : ℝ} (b : 0≤q) (e : q<1) :
    Summable (fun n : ℕ => (n:ℝ)^4*q^n) :=
  summable_pow_mul_geometric_of_norm_lt_one 4 (by rw [Real.norm_of_nonneg b];exact e)
#print axioms target
#print axioms overlap
#print axioms expand
#print axioms noise
#print axioms decay
#print axioms sum
end Triple
