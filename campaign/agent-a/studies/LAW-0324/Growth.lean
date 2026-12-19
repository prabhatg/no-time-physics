import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset
namespace Growth
theorem gaussianStep (v b : ℝ) (h : 0<v) (hb : 0≤b) :
    1/v * (1/(1/v+b))=1/(1+v*b) := by
  field_simp
  ring

theorem stop (x y z : ℝ) (h : 0<y) (k : 0<z) :
    x/y*(y/z)=x/z := by field_simp

theorem bell : (6/5 : ℝ) ≠ 5/4 := by norm_num
theorem retry : (20/147 : ℝ) ≠ 8168/59613 := by norm_num

theorem noSignal (P Q A B : Prop) (same : P ↔ Q) (samePast : A ↔ B) :
    (P ∧ A) ↔ (Q ∧ B) := and_congr same samePast

theorem minors {α : Type} (s : Finset α) :
    (∑ t ∈ s.powerset, (1/4:ℝ)^t.card)=(5/4:ℝ)^s.card := by
  have h := Finset.prod_one_add (s:=s) (f:=fun _ => (1/4:ℝ))
  norm_num at h
  simpa [div_pow] using h.symm

theorem survival (d : ℝ) (j : ℕ) (h : (5/4:ℝ)^j ≤ d) :
    1/d ≤ (4/5:ℝ)^j := by
  have p : 0 < (5/4:ℝ)^j := by positivity
  rw [div_le_iff₀ (lt_of_lt_of_le p h)]
  have a := mul_le_mul_of_nonneg_left h (show 0 ≤ (4/5:ℝ)^j by positivity)
  rw [← mul_pow] at a
  norm_num at a
  exact a

theorem thinning (q : ℝ) :
    (q+q*(4/5))/2=q*(9/10) := by ring

theorem geom (n : ℕ) :
    (∑ i ∈ range n,2*(9/10:ℝ)^i)=20*(1-(9/10:ℝ)^n) := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,ih,pow_succ];ring

theorem harmonic (n : ℕ) (p : ℕ → ℝ)
    (lo : ∀ i,1 ≤ p i) (hi : ∀ i,p i ≤ 20) :
    (∑ i ∈ range n,1/((i:ℝ)+1)) ≤ (∑ i ∈ range n,p i/((i:ℝ)+1)) ∧
    (∑ i ∈ range n,p i/((i:ℝ)+1)) ≤ 20*(∑ i ∈ range n,1/((i:ℝ)+1)) := by
  constructor
  · exact sum_le_sum fun i _ => div_le_div_of_nonneg_right (lo i) (by positivity)
  · rw [mul_sum]
    apply sum_le_sum
    intro i _
    rw [← mul_div_assoc,mul_one]
    exact div_le_div_of_nonneg_right (hi i) (by positivity)

theorem budget (B r s : ℝ) (hr : 0<r) (h : s*(r/2)^2≤r*B) :
    r*s/4 ≤ B := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith only [h]

theorem click (b : ℝ) (h : 0 ≤ b) :
    b/(1+b)+b^2/(1+b)=b := by field_simp;ring

theorem rival (p q d : ℝ) :
    (1-q)*((-d*p)*q^2+d*q^3)=d*(1-q)*q^2*(q-p) := by ring

theorem weyl (c l a b : ℝ) :
    (c/3*l+c/6*(a+b))-(c/3*l+c/6*(-a-b))=c/3*(a+b) := by ring
end Growth
#print axioms Growth.gaussianStep
#print axioms Growth.stop
#print axioms Growth.bell
#print axioms Growth.retry
#print axioms Growth.noSignal
#print axioms Growth.minors
#print axioms Growth.survival
#print axioms Growth.thinning
#print axioms Growth.geom
#print axioms Growth.harmonic
#print axioms Growth.budget
#print axioms Growth.click
#print axioms Growth.rival
#print axioms Growth.weyl
