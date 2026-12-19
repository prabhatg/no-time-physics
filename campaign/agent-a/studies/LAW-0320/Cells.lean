import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Ring.Finset
open Finset
namespace Cells

theorem bond (a b x y : ℝ) (ha : 0<a) (hb : 0<b) :
    (Real.sqrt a*x)*(Real.sqrt b*y)/(2*Real.sqrt (a*b))=x*y/2 := by
  rw [Real.sqrt_mul ha.le]
  field_simp
  ring

theorem resplit (a b c d x y : ℝ) (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d) :
    (Real.sqrt a*x)*(Real.sqrt b*y)/(2*Real.sqrt (a*b))=
    (Real.sqrt c*x)*(Real.sqrt d*y)/(2*Real.sqrt (c*d)) :=
  (bond a b x y ha hb).trans (bond c d x y hc hd).symm

theorem norm_split (a b x : ℝ) (ha : 0<a) (hb : 0<b) :
    (Real.sqrt (a+b)*x)^2=(Real.sqrt a*x)^2+(Real.sqrt b*x)^2 := by
  simp only [mul_pow, Real.sq_sqrt ha.le, Real.sq_sqrt hb.le, Real.sq_sqrt (add_pos ha hb).le]
  ring

variable {ι : Type} [Fintype ι]

theorem gauss_sum (s l : ι → ℝ) (p : ι ≃ ι) (flip : ∀ i,s (p i) = -s i) :
    ∑ i,s i*(l i-l (p i))=2*∑ i,s i*l i := by
  have t : ∑ i,s i*l (p i) = -(∑ i,s i*l i) := by
    conv => rhs; rw [←Equiv.sum_comp p (fun i => s i*l i)]
    simp [flip]
  simp_rw [mul_sub]
  rw [sum_sub_distrib,t]
  ring

theorem uniform (s l : ι → ℝ) (p : ι ≃ ι) (flip : ∀ i,s (p i) = -s i)
    (h : ∀ i,s i^2=1) (hs : ∑ i,s i=0) (a e q : ℝ) :
    (∑ i,e^2*a/2*((l i+q-s i/4)^2-(l i+q)^2)) =
    -(e^2*a/8)*(∑ i,s i*(l i-l (p i))) + ∑ _i : ι,e^2*a/32 := by
  have rule (i : ι) :
      e^2*a/2*((l i+q-s i/4)^2-(l i+q)^2) =
      -(e^2*a/4)*(s i*l i) + (-(e^2*a*q/4)*s i) + e^2*a/32 := by
    linear_combination e^2*a/32*h i
  simp_rw [rule]
  rw [sum_add_distrib,sum_add_distrib,←mul_sum,←mul_sum,hs,gauss_sum s l p flip]
  ring

theorem visible (a d e : ℝ) (hd : d≠0) (he : e≠0) :
    e^2*(a+d)/2 ≠ e^2*a/2 := by
  intro h
  have h' : e^2*d=0 := by linarith
  exact (mul_ne_zero (pow_ne_zero 2 he) hd) h'

theorem unchanged (a b d : ℝ) : (a+d+b-d)/2=(a+b)/2 := by ring
theorem crossing (j r m : ℝ) (h : j*(j+1)*r=4*m) :
    j*(j+1)*r/2=2*m := by linarith

-- Generic physical basis states, diagonal action of the Gauss label is zero.
theorem singlet_mix (a b g h : ℝ) (hg : g=0) (hh : h=0) :
    a*g+b*h=0 := by rw [hg,hh];ring

theorem lapse_rivals (v w : ℝ) (h : 0<v) (l : v<w) :
    1/w < 1/v ∧ v < w := ⟨one_div_lt_one_div_of_lt h l,l⟩
end Cells
#print axioms Cells.bond
#print axioms Cells.resplit
#print axioms Cells.norm_split
#print axioms Cells.gauss_sum
#print axioms Cells.uniform
#print axioms Cells.visible
#print axioms Cells.unchanged
#print axioms Cells.crossing
#print axioms Cells.singlet_mix
#print axioms Cells.lapse_rivals
