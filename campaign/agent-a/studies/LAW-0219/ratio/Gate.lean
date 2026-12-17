import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real
namespace Gate

-- At fixed x,y, substitute z=v*x*y, enlarging the support to the square.
theorem volume (d : ℝ) :
    (∫ x in (0:ℝ)..1, (∫ y in (0:ℝ)..1, 12*d*x*y)) = 3*d := by
  have lin (a b c : ℝ) : (∫ x in a..b, c*x) = c*((b^2-a^2)/2) := by
    rw [intervalIntegral.integral_const_mul, integral_id]
  simp_rw [lin]
  rw [intervalIntegral.integral_mul_const, lin]
  ring

-- The normalized conditional volume is 1. Integrate z from max(0,x+y-1) to xy.
theorem width (x : ℝ) :
    (∫ y in (0:ℝ)..(1-x), x*y) +
    (∫ y in (1-x)..(1:ℝ), (1-x)*(1-y)) = x*(1-x)/2 := by
  rw [intervalIntegral.integral_const_mul,integral_id,intervalIntegral.integral_const_mul,
    intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop),
    integral_id, intervalIntegral.integral_const, smul_eq_mul]
  ring

theorem total :
    (∫ x in (0:ℝ)..1, 12 * (x*(1-x)/2)) = 1 := by
  have h : (fun x : ℝ => 12 * (x*(1-x)/2)) = fun x => 6*x - 6*x^2 := by
    funext x
    ring
  rw [h,intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
    (by apply Continuous.intervalIntegrable;fun_prop)]
  rw [intervalIntegral.integral_const_mul,integral_id,intervalIntegral.integral_const_mul,integral_pow]
  norm_num

theorem veto (v w a e : ℝ) (err : |v-w| ≤ e) (hit : e < |w-a|) (eq : v=a) : False := by
  subst a
  rw [abs_sub_comm] at err
  linarith

theorem guard (v w a e : ℝ) (err : |v-w| ≤ e) (ok : 2*e < |v-a|) : e < |w-a| := by
  linarith [abs_sub_le v w a]

theorem scale (r H b m n : ℝ) (hr : 0<r)
    (hb : H<b) (fac : b=m*n) (mn : 0≤n)
    (c : m*r^2 ≤ 2) (d : n*r^2 ≤ 2) : H*r^4 < 4 := by
  have t : m*r^2*(n*r^2) ≤ 2*2 := mul_le_mul c d (by positivity) (by norm_num)
  have u : b*r^4 = m*r^2*(n*r^2) := by rw [fac];ring
  nlinarith [mul_lt_mul_of_pos_right hb (show 0<r^4 by positivity)]

theorem loss (H C : ℝ) (h : 4 ≤ H) (cover : 2*C ≤ H*(H+3)) :
    3*C*(4/(32*H^2)) ≤ 21/64 := by
  have : 0<H := by linarith
  rw [← mul_div_assoc, div_le_iff₀ (by positivity)]
  nlinarith

theorem angular (E F c T : ℝ) (hc : -1 ≤ c ∧ c ≤ 1)
    (e : 0 ≤ E) (f : 0 ≤ F) (t : 0<T) :
    (T^2-2*T*E)*(T^2-2*T*F) -
      T^2*(T^2-2*T*(E+F)+2*E*F*(1-c)) = 2*T^2*E*F*(1+c)
    ∧ 0 ≤ 2*T^2*E*F*(1+c) ∧ 0 ≤ 2*E*F*(1-c) := by
  have : 0 ≤ 1+c := by linarith
  have : 0 ≤ 1-c := by linarith
  exact ⟨by ring,by positivity,by positivity⟩

#print axioms volume
#print axioms width
#print axioms total
#print axioms veto
#print axioms guard
#print axioms scale
#print axioms loss
#print axioms angular
end Gate
