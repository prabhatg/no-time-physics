import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
open Finset
namespace Field
variable {ι : Type} [Fintype ι]
theorem cancel (A : ι → ι → ℝ) (x : ι → ℝ)
    (skew : ∀ i j,A i j = -A j i) :
    (∑ i,∑ j,x i*A i j*x j) = 0 := by
  have h : (∑ i,∑ j,x i*A i j*x j) = -(∑ i,∑ j,x i*A i j*x j) := by
    conv => rhs;rhs;rw [sum_comm]
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro i _
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro j _
    rw [skew i j];ring
  linarith
theorem schur (A : ι → ι → ℝ) (x k : ι → ℝ)
    (skew : ∀ i j,A i j = -A j i)
    (solve : ∀ i,k i = x i + ∑ j,A i j*x j) :
    (∑ i,x i*k i) = ∑ i,(x i)^2 := by
  simp_rw [solve,mul_add,mul_sum,sum_add_distrib]
  have f (i j : ι) : x i*(A i j*x j)=x i*A i j*x j := by ring
  simp_rw [f,cancel A x skew,add_zero,pow_two]
theorem permissible (x : ι → ℝ) :
    0 < 1/(1+∑ i,(x i)^2) ∧ 1/(1+∑ i,(x i)^2) ≤ 1 := by
  have h : 0 ≤ ∑ i,(x i)^2 := sum_nonneg fun _ _ => sq_nonneg _
  exact ⟨div_pos (by norm_num) (by linarith), (div_le_iff₀ (by linarith)).mpr (by linarith)⟩
theorem telescope (d : ℕ → ℝ) (pos : ∀ i,0<d i) (n : ℕ) :
    ∏ i ∈ range n,d i/d (i+1) = d 0/d n := by
  induction n with
  | zero => simp [ne_of_gt (pos 0)]
  | succ n ih =>
    rw [prod_range_succ,ih]
    exact div_mul_div_cancel₀ (pos n).ne'
theorem localCausal (q u x y : ι → ℝ) (past : ∀ i,q i ≠ 0 → x i = y i) :
    (∑ i,q i*(x i-u i))=∑ i,q i*(y i-u i) := by
  apply sum_congr rfl
  intro i _
  by_cases h : q i=0
  · simp [h]
  · rw [past i h]
theorem flag (a b : ℝ) (x : a≤1) (y : b≤1) :
    0≤1-a-b+a*b := by nlinarith [mul_nonneg (sub_nonneg.mpr x) (sub_nonneg.mpr y)]
theorem triple (c : ℝ) : (1+1/4)*(1+1/4+c^2)-(c/2)^2 =
    1+2/4+c^2+1/16 := by ring
theorem dark (x : ℝ) (h : 0<x) (u : x<1) : x*x<x := by nlinarith
theorem overlap (x : ℝ) (h : 0<x) :
    1+8*x+10*x^2<1+8*x+12*x^2+3*x^3 := by
  nlinarith [sq_pos_of_pos h,mul_pos h (sq_pos_of_pos h)]
theorem gauge (x : ℝ) (h : 0<x) : 2*(x+1) < 4*x^2+9*x+3 := by nlinarith [sq_nonneg x]
theorem contrast (q : ℝ) :
    ((9+2*q)/8-(9-2*q)/8)/((9+2*q)/8+(9-2*q)/8)=2*q/9 := by
  rw [show (9+2*q)/8+(9-2*q)/8=9/4 by ring];ring
theorem ruler (x : ℝ) : (1-x)^2-(-x)^2=1-2*x := by ring
end Field
#print axioms Field.cancel
#print axioms Field.schur
#print axioms Field.permissible
#print axioms Field.telescope
#print axioms Field.localCausal
#print axioms Field.flag
#print axioms Field.triple
#print axioms Field.dark
#print axioms Field.overlap
#print axioms Field.gauge
#print axioms Field.contrast
#print axioms Field.ruler
