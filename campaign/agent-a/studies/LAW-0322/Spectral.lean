import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
open Finset
namespace Spectral
variable {ι : Type} [Fintype ι]
theorem positive (s : ι → ℝ) (μ : ℝ) (hm : 0 ≤ μ) :
    0 ≤ (∑ i,Real.log (1+μ*(s i)^2))/2 := by
  apply div_nonneg _ (by norm_num)
  apply sum_nonneg
  intro i _
  apply Real.log_nonneg
  exact le_add_of_nonneg_right (mul_nonneg hm (sq_nonneg _))

theorem costSlope (x y k : ℝ) :
    2*k*y-k*x=k*(2*y-x) := by ring
theorem costSign (x y k : ℝ) (h : 2*y<x) (hk : 0<k) :
    2*k*y-k*x<0 := by rw [costSlope];exact mul_neg_of_pos_of_neg hk (sub_neg.mpr h)
theorem fixed (p : ι → ℝ) (a : ℝ) (ha : 0<a) (i : ι) :
    p i*a/(∑ j,p j*a)=p i/(∑ j,p j) := by
  rw [← sum_mul]; exact mul_div_mul_right _ _ ha.ne'

noncomputable def da (t : ℝ) := (4*t^4-16*t^3+144*t^2-176*t+249)/64
noncomputable def db (t : ℝ) := (5*t^4-20*t^3+40*t^2-40*t+64)/16
theorem difference (t : ℝ) :
    db t-da t=(16*t^4-64*t^3+16*t^2+16*t+7)/64 := by unfold da db;ring
theorem small (t : ℝ) (lo : 0≤t) (hi : t≤1/2) :
    da t<db t := by
  have a : 64*t^3≤32*t^2 := by nlinarith [mul_nonneg (sq_nonneg t) (sub_nonneg.mpr hi)]
  have b : 16*t^2≤8*t := by nlinarith
  have d := difference t
  nlinarith only [a,b,d,lo,show 0≤t^4 by rw [show t^4=(t^2)^2 by ring];exact sq_nonneg _]
theorem reversed : db 1 < da 1 := by norm_num [da,db]
theorem ratioShift (a b : ℝ) (ha : 0<a) (hb : a<b) :
    a/(a+b)<1/2 := by
  rw [div_lt_div_iff₀ (by linarith : 0<a+b) (by norm_num : (0:ℝ)<2)]
  linarith
theorem noFit (a b f r : ℝ) (lt : a+2*r<b) (h : f-a≤r) : r<b-f := by linarith
theorem errorPerEvent (a b f r k : ℝ) (hk : 0<k)
    (lt : a+12*r<b) (h : f-k*a≤6*k*r) : 6*k*r<k*b-f := by
  nlinarith only [h,mul_pos hk (sub_pos.mpr lt)]
theorem lapseRuler (n a t : ℝ) (ha : a ≠ 0) (ht : t=n/a) :
    n*a*t=n^2 ∧ n*a=t*a^2 := by
  subst t;constructor <;> field_simp <;> ring
end Spectral
#print axioms Spectral.positive
#print axioms Spectral.costSlope
#print axioms Spectral.costSign
#print axioms Spectral.fixed
#print axioms Spectral.difference
#print axioms Spectral.small
#print axioms Spectral.reversed
#print axioms Spectral.ratioShift
#print axioms Spectral.noFit
#print axioms Spectral.errorPerEvent
#print axioms Spectral.lapseRuler
