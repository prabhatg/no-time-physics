import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
open Real MeasureTheory
namespace Paired
theorem weight (z r : ℝ) (hz : 0 < z) :
    (∫ t in (0 : ℝ)..r, exp (-(z*t))) = (1-exp (-(z*r)))/z := by
  let f := fun t => -exp (-(z*t))/z
  have h : ∀ t ∈ Set.uIcc (0:ℝ) r, HasDerivAt f (exp (-(z*t))) t := by
    intro t _
    convert (((((hasDerivAt_id' t).const_mul z).neg).exp).neg.div_const z) using 1
    field_simp
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt h (by apply Continuous.intervalIntegrable; fun_prop)]
  simp [f]
  ring

theorem kernel (x : ℝ) :
    exp (-(4*x)) - 4*exp (-x)+3 = 3-4*exp (-x)+(exp (-x))^4 := by
  rw [show -(4*x) = (4:ℕ)*(-x) by norm_num, exp_nat_mul]
  ring

theorem echo (r q x y a b : ℝ) (hq : 0 < q)
    (u : q * exp x = r * exp a) (v : q * exp y = r * exp b) : y-x = b-a := by
  apply Real.exp_injective
  rw [exp_sub,exp_sub,div_eq_div_iff (exp_pos x).ne' (exp_pos a).ne']
  apply mul_left_cancel₀ hq.ne'
  rw [←mul_assoc,v,mul_comm (exp b) (exp x),←mul_assoc,u]
  ring
#print axioms weight
#print axioms kernel
#print axioms echo
end Paired
