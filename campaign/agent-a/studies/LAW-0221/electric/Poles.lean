import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology
namespace Poles

theorem sign (n : ℕ) : cos (n*π) = (-1)^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [Nat.cast_succ,add_mul,one_mul,cos_add,ih,sin_pi,cos_pi,pow_succ]; ring

theorem residue (n : ℕ) :
    Tendsto (fun h => h / sin (n*π+h)) (𝓝[≠] (0 : ℝ)) (𝓝 ((-1:ℝ)^n)) := by
  have a := hasDerivAt_iff_tendsto_slope_zero.mp (Real.hasDerivAt_sin ((n:ℝ)*π))
  rw [sign] at a
  have b := a.inv₀ (pow_ne_zero n (show (-1:ℝ) ≠ 0 by norm_num))
  simp only [Real.sin_nat_mul_pi,sub_zero,← inv_pow,inv_neg,inv_one] at b
  simpa only [Real.sin_nat_mul_pi,sub_zero,smul_eq_mul,mul_inv_rev,inv_inv,
    inv_pow,inv_neg,inv_one,div_eq_mul_inv,mul_comm] using b

theorem factor (n : ℕ) (hn : 0<n) (t e : ℝ) (_he : 0<e) :
    -(2*π) * ((-1:ℝ)^n * exp (-(t*(n*π/e))) / ((16*π^2)*(n*π/e)^2)) =
    e^2/(8*π^3) * ((-1:ℝ)^(n+1)*exp (-(t*(n*π/e)))/(n:ℝ)^2) := by
  have h : 0<(n:ℝ) := by exact_mod_cast hn
  rw [pow_succ]
  field_simp
  ring

theorem paired (R w g : ℝ) (hw : 0<w) (hg : g^2=1/w) :
    w*(g*(R*g))=R := by
  rw [show w*(g*(R*g))=w*g^2*R by ring,hg]
  field_simp

theorem first (x : ℝ) (p : 0 ≤ x) (q : x ≤ 1) :
    3*x/4 ≤ x-x^2/4 ∧ x-x^2/4 ≤ x := by
  constructor <;> nlinarith

theorem evenField (E q : ℝ) : |(-q)*E|=|q*E| ∧ |q*(-E)|=|q*E| := by
  simp

theorem reciprocalIntegral (R : ℝ) :
    (∫ x in (0:ℝ)..R, x * exp (-x)) = 1-(R+1)*exp (-R) := by
  have d : ∀ x ∈ Set.uIcc 0 R, HasDerivAt (fun x => -(x+1)*exp (-x))
      (x * exp (-x)) x := by
    intro x _
    have u := hasDerivAt_id' x
    convert ((u.add_const 1).neg.mul u.neg.exp) using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d
    (by apply Continuous.intervalIntegrable; fun_prop)]
  simp
  ring

theorem trace (z : ℝ) :
    (4/π) * (1/(8*π^5) * ((1-2/2^4)*(π^4/90))*z) =
     7/(1440*π^2)*z := by
  field_simp
  ring
#print axioms reciprocalIntegral
#print axioms trace
#print axioms sign
#print axioms residue
#print axioms factor
#print axioms paired
#print axioms first
#print axioms evenField
end Poles
