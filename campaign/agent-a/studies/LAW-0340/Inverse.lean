import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

import Mathlib.Tactic.LinearCombination
namespace Inverse
noncomputable section
theorem jacobian {n : ℕ} (D : Matrix (Fin n) (Fin n) ℝ)
    (h : ∀ i j, i < j → D i j = 0) (d : ∀ i, D i i=1) : D.det = 1 := by
  rw [Matrix.det_of_lowerTriangular D (fun {i j} h' => h i j h')]
  simp [d]

theorem defect {R : Type*} [Ring R] (G D H E : R)
    (inv : G*D=1) (res : D*H=1+E) : G-H = -(G*E) := by
  have t : H = G+G*E := by
    calc
      H = G*(D*H) := by rw [← mul_assoc, inv, one_mul]
      _ = _ := by rw [res, mul_add, mul_one]
  rw [t]
  noncomm_ring

-- Bound at an entry attaining maximal correction. G E = H E + (G-H) E.
theorem correction {n : ℕ} (X E : Matrix (Fin n) (Fin n) ℝ)
    (i j : Fin n) (e a : ℝ) (small : n*e < (1:ℝ))
    (bound : ∀ k, |E k j| ≤ e) (mx : ∀ k, |X i k| ≤ |X i j|)
    (step : |X i j| ≤ a + |(X*E) i j|) :
    |X i j| ≤ a / (1-n*e) := by
  have h : |(X*E) i j| ≤ n * (|X i j| * e) := by
    rw [Matrix.mul_apply]
    apply le_trans (Finset.abs_sum_le_sum_abs _ _)
    calc
      _ ≤ ∑ _k : Fin n, |X i j| * e := by
        apply Finset.sum_le_sum
        intro k _
        rw [abs_mul]
        exact mul_le_mul (mx k) (bound k) (abs_nonneg _) (abs_nonneg _)
      _ = _ := by simp
  apply (le_div_iff₀ (sub_pos.mpr small)).2
  linarith

variable (x y a b c d r s t u v w : ℝ)
theorem positivePart : (max x 0 - max y 0)^2 ≤ (x-y)^2 := by
  rcases le_total x 0 with h|h <;> rcases le_total y 0 with k|k
  · rw [max_eq_right h, max_eq_right k]; nlinarith [sq_nonneg (x-y)]
  · rw [max_eq_right h, max_eq_left k]; nlinarith [mul_nonpos_of_nonpos_of_nonneg h k]
  · rw [max_eq_left h, max_eq_right k]; nlinarith [mul_nonpos_of_nonneg_of_nonpos h k]
  · rw [max_eq_left h, max_eq_left k]

theorem pick (ht : 0 < t) (hy : 0 < y) :
    0 < (y*(x+t)-x*y)/((x+t)^2+y^2) := by
  apply div_pos
  · nlinarith [mul_pos ht hy]
  · positivity
theorem deformation (hc : 0 ≤ c) (hc' : 2*c < 1) :
    0 < 1+c*(t^2-4*t+2) := by
  nlinarith [mul_nonneg hc (sq_nonneg (t-2))]
theorem zero_exclusion (ha : 0 < a) (hb : b ≤ 0) (h : a=b+3*c) : c ≠ 0 := by
  intro hc; linarith
theorem cutSign (hw : 0 ≤ w) : (t-3)*(3-t)*t^2*w ≤ 0 := by
  nlinarith [mul_nonneg (mul_nonneg (sq_nonneg (t-3)) (sq_nonneg t)) hw]
theorem spectralTail (hs : 0 < s) (ht : 0 ≤ t) (h : t ≤ s) (hw : 0 < w)
    (mass : w/(s+t) ≤ x) : w/2 ≤ s*x := by
  have a' := (div_le_iff₀ (by linarith : 0 < s+t)).mp mass
  have hx : 0 < x := lt_of_lt_of_le (by positivity) mass
  nlinarith [mul_le_mul_of_nonneg_right h hx.le]
theorem strictPart (ha : 0 < 1+a) (hb : 0 < 1+a-x) :
    1/(1+a-x)-1/(1+a)=x/((1+a)*(1+a-x)) := by
  rw [div_sub_div _ _ hb.ne' ha.ne', mul_comm (1+a-x)]
  congr 1 <;> ring
theorem escape (hr : 0 < r) (ha : 0 ≤ a) :
    2/(1+a/r)^2 = 2*r^2/(r+a)^2 := by field_simp
theorem wedge :
    (x*y+a*u*v)*((2*t-1)*u*v) -
    ((2*t-1)*(x*y+a*u*v)+2*u*y)*(u*v) = -2*u^2*v*y := by ring
theorem twoBanks
    (h1 : u ≤ 2*a*b) (h2 : v ≤ 2*c*d) (hp : 0 ≤ u+v) :
    (u+v)^2 ≤ 4*(a^2+c^2)*(b^2+d^2) := by
  have h := mul_self_le_mul_self hp (by linarith : u+v ≤ 2*a*b+2*c*d)
  nlinarith [sq_nonneg (a*d-b*c)]
theorem cancellation : (|-1/960| + |1/960|)/2 = (1:ℝ)/960 := by norm_num
theorem cost (hv : 0 < v) (hu : 1 ≤ 4*v*u) (h : 2*w+1 ≥ u+v) :
    1/(4*v) ≤ 2*w+1-v := by
  rw [div_le_iff₀ (by positivity : (0:ℝ)<4*v)]
  nlinarith [mul_le_mul_of_nonneg_left h (by positivity : (0:ℝ) ≤ v)]
theorem overlap {K : Type*} [Field K] [CharZero K] (i V B T : K) (hi : i^2 = -1) :
    (1+5*V/8-i*T/4)*(1-i*T/4)-(5*T/8-i*B/4)*(-i*V/4)
    = 1+5*V/8-i*T/2+(V*B-T^2)/16 := by
  have h : i^2 + 1 = 0 := by rw [hi]; ring
  linear_combination (T^2/16-V*B/16) * h
theorem ruler (ha : 0 < a) (hb : 0 < b) : (u*b)*(a*v)/(a*b)=u*v := by
  field_simp; ring
theorem bias (hz : 0 < x) (hr : 0 < r) :
    (r*u)*(r*v)/r*((1-y)/(r*x)) = u*v/x*(1-y) := by
  field_simp; ring
theorem target (hk : 0 < s) (h : s ≤ t) (hl : 7*x ≤ 100*w*s^5)
    (hw : 0 ≤ w) : 7*x ≤ 100*w*t^5 :=
  hl.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hk.le h 5) (by positivity))
theorem port : (1-x)/2+(1+x)/2=1 := by ring
#print axioms jacobian
#print axioms defect
#print axioms correction
#print axioms positivePart
#print axioms pick
#print axioms deformation
#print axioms zero_exclusion
#print axioms cutSign
#print axioms spectralTail
#print axioms strictPart
#print axioms escape
#print axioms wedge
#print axioms twoBanks
#print axioms cancellation
#print axioms cost
#print axioms overlap
#print axioms ruler
#print axioms bias
#print axioms target
#print axioms port

theorem reweight : (1-s/6)*(3-s/2)=(3-s/2)^2/3 := by ring
theorem portZero (h : ∀ t : ℝ, 0 < t → 0 ≤ (1-x*t)*(6-t)) : x=1/6 := by
  have hx : 0 < x := by linarith [h 12 (by norm_num)]
  have ht : 0 < (6*x+1)/(2*x) := by positivity
  have e : ((1-x*((6*x+1)/(2*x)))*(6-(6*x+1)/(2*x)))*(4*x) = -(6*x-1)^2 := by
    field_simp
    ring
  have p := mul_nonneg (h _ ht) (show 0 ≤ 4*x by positivity)
  rw [e] at p
  nlinarith [sq_nonneg (6*x-1)]
theorem reciprocal (ha : 0 < a) (h : 0 < a-x) (hx : 0 < x) (hs : 0 < s) :
    1/(s*(1/(a-x)-1/a))=a^2/(s*x)-a/s := by
  rw [div_sub_div _ _ h.ne' ha.ne', show 1*a-(a-x)*1=x by ring]
  field_simp
  ring
theorem markedPole (hy : 0 < y) (ha : 0 < a) (hu : 0 < u) (hv : 0 < v) :
    0 < a^2*y/u + a*y/v := by positivity
theorem sourceRank (h : a≠0) : (a*u)*(a*v)/a^2=u*v := by field_simp; ring
#print axioms reweight
#print axioms portZero
#print axioms reciprocal
#print axioms markedPole
#print axioms sourceRank
end
end Inverse
