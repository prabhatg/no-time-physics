import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Topology.Algebra.Field
open scoped BigOperators
open Set
namespace Pole
variable {ι : Type} (F : Finset ι) (w d : ι → ℝ) (m k : ℝ)
noncomputable def D (x : ℝ) := m*x+k+∑ i ∈ F, w i * (x/(x+d i))
variable (hw : ∀ i ∈ F, 0 ≤ w i) (hd : ∀ i ∈ F, 0 < d i) (hm : 0<m)
theorem at_zero : D F w d m k 0=k := by simp [D]
include hw hd hm in
theorem increasing {x y : ℝ} (hx : 0≤x) (h : x<y) :
    D F w d m k x < D F w d m k y := by
  unfold D
  apply add_lt_add_of_lt_of_le (add_lt_add_right (mul_lt_mul_of_pos_left h hm) k)
  apply Finset.sum_le_sum
  intro i hi
  have p := hd i hi
  apply mul_le_mul_of_nonneg_left _ (hw i hi)
  apply (div_le_div_iff₀ (by linarith : 0<x+d i) (by linarith : 0<y+d i)).mpr
  nlinarith
include hd in
theorem continuity (u : ℝ) : ContinuousOn (D F w d m k) (Icc 0 u) := by
  unfold D
  apply ContinuousOn.add ((continuousOn_const.mul continuousOn_id).add continuousOn_const)
  apply continuousOn_finset_sum
  intro i hi
  refine continuousOn_const.mul (continuousOn_id.div (continuousOn_id.add continuousOn_const) ?_)
  intro x hx
  exact ne_of_gt (add_pos_of_nonneg_of_pos hx.1 (hd i hi))
include hw hd hm in
theorem positive_pole :
    (∃! x : ℝ, 0<x ∧ D F w d m k x=0) ↔ k<0 := by
  have inc := @increasing ι F w d m k hw hd hm
  constructor
  · rintro ⟨x,⟨hx,eq⟩,_⟩
    have h := inc (le_refl 0) hx
    rwa [at_zero,eq] at h
  intro hn
  let u := -k/m
  have hu : 0<u := div_pos (neg_pos.mpr hn) hm
  have top : 0≤D F w d m k u := by
    unfold D
    have cancel : m*u+k=0 := by
      dsimp [u]
      field_simp
      ring
    rw [cancel,zero_add]
    exact Finset.sum_nonneg (fun i hi => mul_nonneg (hw i hi)
      (div_nonneg hu.le (add_pos hu (hd i hi)).le))
  have ex := intermediate_value_Icc hu.le (continuity F w d m k hd u)
    (show (0:ℝ) ∈ Icc (D F w d m k 0) (D F w d m k u) from
      ⟨by rw [at_zero];exact hn.le,top⟩)
  obtain ⟨x,hx,e⟩ := ex
  refine ⟨x,⟨lt_of_le_of_ne hx.1 ?_,e⟩,?_⟩
  · intro h
    rw [←h,at_zero] at e
    exact hn.ne e
  rintro y ⟨hy,ey⟩
  rcases lt_trichotomy y x with h|h|h
  · have t := inc hy.le h
    linarith
  · exact h
  · have t := inc hx.1 h
    linarith
include hw hd hm in
theorem imaginary (a b : ℝ) (hb : b≠0) :
    b*(m+∑ i ∈ F, w i*d i/((a+d i)^2+b^2)) ≠ 0 := by
  apply mul_ne_zero hb
  apply ne_of_gt
  apply add_pos_of_pos_of_nonneg hm
  exact Finset.sum_nonneg fun i hi => div_nonneg (mul_nonneg (hw i hi) (hd i hi).le)
    (add_nonneg (sq_nonneg _) (sq_nonneg _))
end Pole
#print axioms Pole.at_zero
#print axioms Pole.increasing
#print axioms Pole.continuity
#print axioms Pole.positive_pole
#print axioms Pole.imaginary
