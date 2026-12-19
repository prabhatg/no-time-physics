import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
open Finset
namespace Mean
variable {ι κ : Type} [Fintype ι] [Fintype κ]

-- An arbitrary list of central counts and their conditional likelihood ratios.
theorem tilt (p n w : ι → ℝ) (hp : ∀ i,0 ≤ p i)
    (neg : ∀ i j,(n i-n j)*(w i-w j) ≤ 0) :
    (∑ i,p i*n i*w i)*(∑ i,p i) ≤ (∑ i,p i*n i)*(∑ i,p i*w i) := by
  have step (i : ι) :
      p i*n i*w i*(∑ j,p j)+p i*(∑ j,p j*n j*w j) ≤
      p i*n i*(∑ j,p j*w j)+p i*w i*(∑ j,p j*n j) := by
    rw [mul_sum,mul_sum,mul_sum,mul_sum,←sum_add_distrib,←sum_add_distrib]
    apply sum_le_sum
    intro j _
    have h := mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (hp i) (hp j)) (neg i j)
    nlinarith only [h]
  have h := sum_le_sum (s:=univ) (fun i _ => step i)
  rw [sum_add_distrib,sum_add_distrib,←sum_mul,←sum_mul,←sum_mul,←sum_mul] at h
  nlinarith only [h]

theorem mono (p n w : ι → ℝ) (hp : ∀ i,0 ≤ p i)
    (mass : 0 < ∑ i,p i) (weighted : 0 < ∑ i,p i*w i)
    (h : ∀ i j,n i ≤ n j → w j ≤ w i) :
    (∑ i,p i*n i*w i)/(∑ i,p i*w i) ≤ (∑ i,p i*n i)/(∑ i,p i) := by
  rw [div_le_div_iff₀ weighted mass]
  apply tilt p n w hp
  intro i j
  rcases le_total (n i) (n j) with l|r
  · exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr l) (sub_nonneg.mpr (h i j l))
  · exact mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr r) (sub_nonpos.mpr (h j i r))

omit [Fintype ι] in
theorem productPrior (n : ι → ℝ) (w : ι → κ → ℝ) (q : κ → ℝ)
    (hq : ∀ j,0≤q j) (h : ∀ i k j,n i ≤ n k → w k j ≤ w i j)
    (i k : ι) (g : n i ≤ n k) :
    (∑ j,q j*w k j) ≤ ∑ j,q j*w i j :=
  sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (h i k j g) (hq j)

-- First-order jet at lambda = 0 for a normalized prior. The derivative of
-- exp(-lambda*beta*cost) at zero is supplied as -beta*cost.
theorem firstOrder (p n c : ι → ℝ) (beta : ℝ)
    (D : ℝ) (quotient :
      D + (∑ i,p i*n i)*(∑ i,p i*(-beta*c i)) = ∑ i,p i*n i*(-beta*c i)) :
    D = -beta*((∑ i,p i*n i*c i)-(∑ i,p i*n i)*(∑ i,p i*c i)) := by
  have f (i : ι) : p i*(-beta*c i) = -beta*(p i*c i) := by ring
  have g (i : ι) : p i*n i*(-beta*c i) = -beta*(p i*n i*c i) := by ring
  simp_rw [f,g,←mul_sum] at quotient
  linarith

theorem finiteShift (p n w : ι → ℝ) (z : ℝ) (nz : z≠0) :
    (∑ i,p i*n i*w i)/z-(∑ i,p i*n i) =
     ((∑ i,p i*n i*w i)-(∑ i,p i*n i)*z)/z := by field_simp;ring

-- Variational lower bound on omitted inverse moment, arbitrary finite omitted spectrum.
theorem trial (w z : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 < z i) (r : ℝ) :
    2*r*(∑ i,w i)-r^2*(∑ i,w i*z i) ≤ ∑ i,w i/z i := by
  rw [mul_sum,mul_sum,←sum_sub_distrib]
  apply sum_le_sum
  intro i _
  apply (le_div_iff₀ (hz i)).mpr
  nlinarith [mul_nonneg (hw i) (sq_nonneg (1-r*z i))]

theorem susceptibility (w z : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 < z i)
    (m : ℝ) (h : m=∑ i,w i*z i) (hp : 0<m) :
    (∑ i,w i)^2/m ≤ ∑ i,w i/z i := by
  have t := trial w z hw hz ((∑ i,w i)/m)
  rw [←h] at t
  convert t using 1
  field_simp
  ring
end Mean
#print axioms Mean.tilt
#print axioms Mean.mono
#print axioms Mean.productPrior
#print axioms Mean.firstOrder
#print axioms Mean.finiteShift
#print axioms Mean.trial
#print axioms Mean.susceptibility

theorem Mean.boltzmann {ι : Type} [Fintype ι] (p n f : ι → ℝ) (b : ℝ)
    (hp : ∀ i,0 ≤ p i) (mass : 0 < ∑ i,p i) (beta : 0 ≤ b)
    (weighted : 0 < ∑ i,p i*Real.exp (-b*f i))
    (h : ∀ i j,n i ≤ n j → f i ≤ f j) :
    (∑ i,p i*n i*Real.exp (-b*f i))/(∑ i,p i*Real.exp (-b*f i)) ≤
    (∑ i,p i*n i)/(∑ i,p i) := by
  apply Mean.mono p n (fun i => Real.exp (-b*f i)) hp mass weighted
  intro i j ij
  exact Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_left (h i j ij) (neg_nonpos.mpr beta))
#print axioms Mean.boltzmann
