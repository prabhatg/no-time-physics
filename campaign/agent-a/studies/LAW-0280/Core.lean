import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Wilson
open Finset
-- w_i=1-cos p_i. Zero of the full four-dimensional denominator.
theorem unique (m x y z t s : ℝ) (hm : 0 ≤ m) (hx : 0 ≤ x)
    (hy : 0 ≤ y) (hz : 0 ≤ z) (ht : 0 ≤ t) (hs : 0 ≤ s) :
    (m+x+y+z+t)^2+s=0 ↔ m=0 ∧ x=0 ∧ y=0 ∧ z=0 ∧ t=0 ∧ s=0 := by
  constructor
  · intro h
    have h0 : m+x+y+z+t=0 := by
      by_contra hn
      have := sq_pos_of_ne_zero hn
      linarith
    rw [h0] at h
    exact ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨rfl,rfl,rfl,rfl,rfl,rfl⟩
    norm_num
theorem piGap (b s x : ℝ) (hb : 0 < b) (hs : 0 ≤ s) (hx : x < 0) :
    0 < b*x^2 - (1+b^2+s)*x + b := by
  have pp := mul_nonneg hb.le (sq_nonneg x)
  have hh := mul_neg_of_pos_of_neg (show 0 < 1+b^2+s by nlinarith) hx
  linarith
theorem upper (b B s : ℝ) (hb : 1 ≤ b) (hB : 7 ≤ B) (hbB : b ≤ B)
    (hs : s ≤ 2*(B-b)) (hh : s ≤ 3) :
    B*(b^2+1+s) ≤ b*(B^2+1) := by
  by_cases hc : b ≤ 3
  · have h1 : b^2 + 1 + s ≤ 7*b := by nlinarith
    have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ B by linarith)
    have h3 := mul_le_mul_of_nonneg_left (show 7*B ≤ B^2+1 by nlinarith) (show 0 ≤ b by linarith)
    linarith
  have hi : 0 ≤ B*(b-2)-1 := by nlinarith
  have h := mul_nonneg (sub_nonneg.mpr hbB) hi
  have h1 := mul_le_mul_of_nonneg_left hs (show 0 ≤ B by linarith)
  nlinarith
theorem lifting (a b c : ℝ) :
    (1-a^2)+(1-b^2)+(1-c^2) ≤ 2*((1+a)+(1+b)+(1+c)) := by
  nlinarith [sq_nonneg (1+a), sq_nonneg (1+b), sq_nonneg (1+c)]
-- numerator of the sum of two static curvatures
theorem elastic (u v R : ℝ) :
    4*(2*(4*u*v+(u-v)^2)-2*(u+v)*(u+v+R)) = -8*(u+v)*R := by ring
theorem obstruction (u v R : ℝ) (hu : 0 < u+v) (hr : 0 < R) :
    4*(2*(4*u*v+(u-v)^2)-2*(u+v)*(u+v+R)) < 0 := by
  rw [elastic]
  exact mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (by norm_num) hu) hr
theorem positiveResidue (a b c d : ℝ) :
    (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2 = (a*d-b*c)^2 := by ring
theorem cone (space time q w : ℝ) (hs : space=time) (ht : 0 < time)
    (pole : space*q^2-time*w^2=0) : q^2=w^2 := by
  rw [hs, ← mul_sub] at pole
  exact sub_eq_zero.mp ((mul_eq_zero.mp pole).resolve_left ht.ne')
-- Any passive ordering and any nonnegative doubly stochastic transition.
variable {I : Type} [Fintype I]
theorem cut (p a : I → ℝ) (P : I → I → ℝ) (b : ℝ)
    (rows : ∀ i, ∑ j, P i j = 1) (cols : ∀ j, ∑ i, P i j = 1)
    (pos : ∀ i j, 0 ≤ P i j)
    (ord : ∀ i j, 0 ≤ (p i-b)*(a j-a i)) :
    0 ≤ ∑ i, ∑ j, P i j * p i * (a j-a i) := by
  have bal : (∑ i, ∑ j, P i j * b * (a j-a i)) = 0 := by
    simp only [mul_sub, sum_sub_distrib]
    rw [sum_comm]
    simp only [← sum_mul, cols, rows, sub_self]
  rw [← bal]
  apply sum_le_sum
  intro i _
  apply sum_le_sum
  intro j _
  nlinarith [mul_nonneg (pos i j) (ord i j)]
theorem ordered (p : I → ℝ) (P : I → I → ℝ)
    (rows : ∀ i, ∑ j, P i j = 1) (cols : ∀ j, ∑ i, P i j = 1)
    (pos : ∀ i j, 0 ≤ P i j)
    (a : I → I → ℝ) (b w : I → ℝ) (hw : ∀ k, 0 ≤ w k)
    (ord : ∀ k i j, 0 ≤ (p i-b k)*(a k j-a k i)) :
    0 ≤ ∑ i, ∑ j, P i j * p i * ((∑ k, w k*a k j)-(∑ k, w k*a k i)) := by
  have h := sum_nonneg (s:=univ) (fun k _ => mul_nonneg (hw k)
    (cut p (a k) P (b k) rows cols pos (ord k)))
  simp only [mul_sum] at h
  rw [sum_comm] at h
  apply le_trans h
  apply sum_le_sum
  intro i _
  rw [sum_comm]
  apply sum_le_sum
  intro j _
  rw [← sum_sub_distrib, mul_sum]
  apply le_of_eq
  apply sum_congr rfl
  intro k _
  ring
theorem swap (p q a b : ℝ) (h : p < q) (g : a < b) :
    q*a+p*b < p*a+q*b := by nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr g)]
end Wilson
#print axioms Wilson.unique
#print axioms Wilson.piGap
#print axioms Wilson.upper
#print axioms Wilson.lifting
#print axioms Wilson.elastic
#print axioms Wilson.obstruction
#print axioms Wilson.positiveResidue
#print axioms Wilson.cone
#print axioms Wilson.cut
#print axioms Wilson.ordered
#print axioms Wilson.swap
