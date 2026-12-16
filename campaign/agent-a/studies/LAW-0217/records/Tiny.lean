import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
namespace Tiny
-- Time-ordered pair at times t,u. d bounds spatial separation.
theorem inside (t u d T : ℝ) (ht : 0≤t) (h : t≤u) (hu : u≤T)
    (hd : 0≤d) (hr : d≤t + (T-u)) (small : T^2<1/2) :
    |(u-t)^2-d^2| < 1/2 := by
  have h₁ : (u-t)^2 ≤ T^2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
  have h₂ : d^2 ≤ T^2 := pow_le_pow_left₀ hd (by linarith) 2
  rw [abs_lt]
  constructor <;> nlinarith

theorem null (s b c : ℝ) (n : ℤ) (hb : 1≤b) (hb' : b≤2) (hc : 1≤c) (hc' : c≤2)
    (he : 2*(n:ℝ) = -s*b*c) (hs : |s|<1/2) : s=0 := by
  have hbc : 0<b*c := mul_pos (by linarith) (by linarith)
  have cap : b*c≤4 := by nlinarith
  have h : |(n:ℝ)|<1 := by
    have hh : |2*(n:ℝ)| < 2 := by
      rw [he,mul_assoc,abs_mul,abs_neg,abs_of_pos hbc]
      nlinarith [mul_lt_mul_of_pos_right hs hbc]
    rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)] at hh
    linarith
  have h' : |n| < 1 := by exact_mod_cast h
  have hn : n=0 := by rw [abs_lt] at h'; omega
  rw [hn,Int.cast_zero,mul_zero,mul_assoc] at he
  exact neg_eq_zero.mp ((mul_eq_zero.mp he.symm).resolve_right (ne_of_gt hbc))

-- The integral over the interior in null coordinates.
theorem sheet (T : ℝ) :
    (∫ v in (0:ℝ)..T, ∫ u in (0:ℝ)..v, (v-u)^2 * (u*v))=T^6/72 := by
  have hi (v : ℝ) : (∫ u in (0:ℝ)..v, (v-u)^2 * (u*v)) = v^5/12 := by
    have e : (fun u : ℝ => (v-u)^2*(u*v)) =
        fun u => v^3*u^1 - 2*v^2*u^2 + v*u^3 := by funext u; ring
    rw [e,intervalIntegral.integral_add (by apply Continuous.intervalIntegrable; fun_prop) (by apply Continuous.intervalIntegrable; fun_prop),
        intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable; fun_prop) (by apply Continuous.intervalIntegrable; fun_prop)]
    simp only [intervalIntegral.integral_const_mul, integral_pow,integral_id]
    norm_num
    ring
  simp_rw [hi,intervalIntegral.integral_div,integral_pow]
  norm_num
  ring

theorem thinning (t p a b : ℝ) (ht : 0<t) (hp : 0<p) (_ha : 0<a) (hb : 0<b) :
    (a*p*t^4)^2/(b*p^2*t^6)=a^2/b*t^2 := by
  field_simp
  ring
#print axioms inside
#print axioms null
#print axioms sheet
#print axioms thinning
end Tiny

namespace Tiny
-- I = ∫_(x,y positive, x+y≤1) xy (1−x−y)^2 dx dy
theorem triangle :
    (∫ x in (0:ℝ)..1, ∫ y in (0:ℝ)..(1-x), x*y*(1-x-y)^2) = 1/360 := by
  have hi (x : ℝ) :
      (∫ y in (0:ℝ)..(1-x), x*y*(1-x-y)^2) = x*(1-x)^4/12 := by
    have e : (fun y : ℝ => x*y*(1-x-y)^2) =
        fun y => x*(1-x)^2*y^1 - (2*x*(1-x))*y^2 + x*y^3 := by funext y; ring
    rw [e,intervalIntegral.integral_add (by apply Continuous.intervalIntegrable; fun_prop)
        (by apply Continuous.intervalIntegrable; fun_prop),
        intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable; fun_prop)
        (by apply Continuous.intervalIntegrable; fun_prop)]
    simp only [intervalIntegral.integral_const_mul, integral_pow]
    norm_num
    ring
  simp_rw [hi,intervalIntegral.integral_div]
  have e : (fun x : ℝ => x*(1-x)^4) =
      fun x => x^1 - 4*x^2 + 6*x^3 - 4*x^4 + x^5 := by funext x; ring
  rw [e]
  repeat' first
    | rw [intervalIntegral.integral_add (by apply Continuous.intervalIntegrable; fun_prop) (by apply Continuous.intervalIntegrable; fun_prop)]
    | rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable; fun_prop) (by apply Continuous.intervalIntegrable; fun_prop)]
  simp only [intervalIntegral.integral_const_mul, integral_pow]
  norm_num
#print axioms triangle
end Tiny
