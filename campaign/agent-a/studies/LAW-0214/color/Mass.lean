import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace Mass
-- Eigenvector line ratio of a 2 x 2 block. x is the diagonal difference.
theorem residue (x r W : ℝ) (hx : 0 < x) (hr : 0 < r) (hw : 0 < W)
    (h : r^2=x^2+4*W^2) :
    (2*W)^2/((x+r)^2+(2*W)^2) = (r-x)/(2*r) := by
  have p : 0 < (x+r)^2+(2*W)^2 := by nlinarith
  field_simp
  nlinarith [congrArg (fun a : ℝ => a*(r-x)) h,congrArg (fun a : ℝ => a*(r+x)) h]

theorem shrink (x y w z r s : ℝ) (hx : 0<x) (hy : 0<y)
    (hr : 0<r) (hs : 0<s) (hw : 0<w) (hz : 0<z)
    (h : r^2=x^2+4*w^2) (g : s^2=y^2+4*z^2) (u : w*y<z*x) :
    (r-x)/(2*r) < (s-y)/(2*s) := by
  have a := mul_pos hw hy
  have b := mul_pos hz hx
  have q : (w*y)^2 < (z*x)^2 := by nlinarith
  have t : (r*y)^2 < (s*x)^2 := by
    nlinarith [congrArg (fun a : ℝ => a*y^2) h,congrArg (fun a : ℝ => a*x^2) g]
  have o : r*y < s*x := by nlinarith [mul_pos hs hx]
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  nlinarith

-- Frequencies and measured frequencies in units of W, centered on k.
theorem precision {ι : Type} (S : Finset ι) (a b x y : ι → ℝ) (d : ℝ)
    (ha : ∀ i ∈ S, 0 ≤ a i)
    (h : ∀ i ∈ S, b i = a i * (x i)^2)
    (h₁ : ∑ i ∈ S, a i ≤ 1) (hd : 0 ≤ d)
    (h₂ : ∀ i ∈ S, -d ≤ y i - x i ∧ y i - x i ≤ d) :
    (∑ i ∈ S, a i * (y i)^2) ≤ (1+d)*(∑ i ∈ S, b i) + (d+d^2) := by
  calc
    _ ≤ ∑ i ∈ S, ((1+d)*b i + (d+d^2)*a i) := by
      apply Finset.sum_le_sum
      intro i hi
      rw [h i hi]
      obtain ⟨l,u⟩ := h₂ i hi
      have e : (y i - x i)^2 ≤ d^2 := by nlinarith
      have f : (y i)^2 ≤ (1+d)*(x i)^2 + (d+d^2) := by
        by_cases t : 0 ≤ x i
        · nlinarith [mul_le_mul_of_nonneg_left u t, mul_nonneg hd (sq_nonneg (x i - 1))]
        · nlinarith [mul_le_mul_of_nonpos_left l (le_of_not_ge t), mul_nonneg hd (sq_nonneg (x i + 1))]
      nlinarith [mul_le_mul_of_nonneg_left f (ha i hi)]
    _ ≤ _ := by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
      nlinarith [mul_le_mul_of_nonneg_left h₁ (show 0 ≤ d+d^2 by nlinarith)]

#print axioms residue
#print axioms shrink
#print axioms precision
end Mass
