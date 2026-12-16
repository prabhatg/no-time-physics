import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real
namespace Octave

theorem window (A s H : ℝ) (lo : s/2 ≤ A) (hi : A≤s)
    (he : s*H^2=4/3) :
    3/2 ≤ 2/(A*H^2) ∧ 2/(A*H^2) ≤ 3 := by
  have p : 0<A*H^2 := by nlinarith
  rw [le_div_iff₀ p,div_le_iff₀ p]
  constructor <;> nlinarith

theorem span (x : ℝ) (lo : 3/2 ≤ x) (hi : x≤3) :
    4/3 * max 1 (x/2) ≤ min 2 x := by
  by_cases h : x≤2
  · rw [max_eq_left (by linarith : x/2≤1),min_eq_right h]
    linarith
  · rw [max_eq_right (by linarith : 1≤x/2),min_eq_left (by linarith : 2≤x)]
    linarith

theorem density (l u A : ℝ) (hl : 0<l) (hu : 4/3*l≤u) :
    (∫ a in l..u, ∫ b in (1:ℝ)..2, (4/A^3)*(1/a)*b) = (6/A^3)*log (u/l) ∧
    log (4/3) ≤ log (u/l) := by
  have q : 0<u := by linarith
  constructor
  · have e : ∀ a : ℝ, (∫ b in (1:ℝ)..2, (4/A^3)*(1/a)*b) = (4/A^3)*(1/a)*(3/2) := by
      intro a
      rw [intervalIntegral.integral_const_mul, integral_id]
      ring
    simp_rw [e]
    rw [intervalIntegral.integral_mul_const,intervalIntegral.integral_const_mul,
      integral_one_div_of_pos hl q, log_div q.ne' hl.ne']
    ring
  · exact log_le_log (by norm_num) ((le_div_iff₀ hl).mpr hu)

theorem gain (D : ℝ) (h : 0<D) :
    π^2*D*(1/(4*π^2*D))=1/4 ∧
    π^2*D*(1/(4*π^2*D))^2=1/(16*π^2*D) := by
  have pp := Real.pi_pos
  constructor <;> field_simp <;> ring

-- Express all exponents in units of 1/80 of a prime power.
theorem exponents :
    let H : ℤ := 96
    let p : ℤ := 80
    let low : ℤ := -5
    let budget := 8*H-9*p+low
    let crowd := 2*(H-p)
    budget=43 ∧ crowd=32 ∧ crowd-budget= -11 ∧
    4*H-5*p= -16 ∧ 6*H-8*p= -64 ∧ 8*H-10*p= -32 := by decide

theorem sum (r C : ℝ) (hr : 0≤r) (h : r<1) (a : ℕ → ℝ)
    (ha : ∀ n, 0 ≤ a n) (hb : ∀ n, a n ≤ C*r^n) : Summable a := by
  exact Summable.of_nonneg_of_le ha hb ((summable_geometric_of_lt_one hr h).mul_left C)

#print axioms window
#print axioms span
#print axioms density
#print axioms gain
#print axioms exponents
#print axioms sum
end Octave
