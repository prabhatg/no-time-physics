import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

open MeasureTheory
namespace PastVolume

theorem reduction (g c : ℝ → ℝ) (hc : c 1 = 0)
    (dc : ∀ x ∈ Set.uIcc (0:ℝ) 1, HasDerivAt c (-g x) x)
    (i : IntervalIntegrable (fun x => x^7*c x^4) volume 0 1)
    (j : IntervalIntegrable (fun x => x^8*g x*c x^3) volume 0 1) :
    (∫ x in (0:ℝ)..1, x^8*g x*c x^3) = 2*(∫ x in (0:ℝ)..1, x^7*c x^4) := by
  have e : (∫ x in (0:ℝ)..1, 8*(x^7*c x^4)-4*(x^8*g x*c x^3)) =
      (1:ℝ)^8*c 1^4-(0:ℝ)^8*c 0^4 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt (f:=fun x => x^8*c x^4)
    · intro x hx
      convert ((hasDerivAt_id' x).pow 8).mul ((dc x hx).pow 4) using 1
      ring
    · exact (i.const_mul 8).sub (j.const_mul 4)
  rw [intervalIntegral.integral_sub (i.const_mul 8) (j.const_mul 4),
      intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,hc] at e
  norm_num at e
  linarith

theorem rival (a : ℝ) (ha : 0<a) :
    let p := 1/(1+a^2)
    p*a+(1-p)*(-1/a) = 0 ∧ p*a^2+(1-p)*(-1/a)^2 = 1 := by
  have h : 0 < 1+a^2 := by nlinarith [sq_nonneg a]
  dsimp
  constructor <;> field_simp <;> ring

theorem covariance (m n : ℝ) (hm : 0<m) (hn : 0<n) :
    m / (m*n) = 1/n := by field_simp

#print axioms reduction
#print axioms rival
#print axioms covariance
end PastVolume
