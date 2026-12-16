import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
noncomputable section
namespace Echo
section
variable {K : Type} [Field K]
theorem eliminate (D u v a b c y : K)
 (h : D*y=u*a+v*b) : D*(c-u*y) = D*c-u*u*a-u*v*b := by
 linear_combination -u*h
theorem closure (x y r : K) :
  (r*x*x)*(r*y*y) = (r*x*y)^2 := by ring
theorem ratio (x y r : K) (hx : x ≠ 0) (hr : r ≠ 0) :
 (r*x*y)/(r*x*x) = y/x := by field_simp; ring
theorem leakage (x y u v a b : K) :
 (a*x^2+b*u^2)*(a*y^2+b*v^2)-(a*x*y+b*u*v)^2 = a*b*(x*v-y*u)^2 := by ring
theorem drivenNull (x y r : K) :
 (r*x*x)*y+(r*x*y)*(-x) = 0 := by ring
end
open Finset
def f (z : ℝ) := 3*z/((4*z+1)*(z+1))
def h (z : ℝ) := 3*z/((16*z+1)*(4*z+1))
def U : ℝ := 14425669875899/49675528125
def V : ℝ := 201251885508884/49675528125
theorem tangent (z : ℝ) (hz : 0 ≤ z) :
    1 - (U*f z - V*h z) =
    (100*z-1329)^2*(7064964*z+625)/(1103900625*(z+1)*(4*z+1)*(16*z+1)) := by
  unfold U V f h
  field_simp
  ring
theorem bound (z : ℝ) (hz : 0 ≤ z) : U*f z - V*h z ≤ 1 := by
  apply sub_nonneg.mp
  rw [tangent z hz]
  positivity
theorem spectral {ι : Type} (I : Finset ι) (z w : ι → ℝ)
  (hz : ∀ i ∈ I, 0 ≤ z i) (hw : ∀ i ∈ I, 0 ≤ w i) :
  U*(∑ i ∈ I, w i * f (z i)) - V*(∑ i ∈ I, w i * h (z i)) ≤ ∑ i ∈ I, w i := by
  rw [mul_sum,mul_sum,← sum_sub_distrib]
  apply sum_le_sum
  intro i hi
  have a := mul_le_mul_of_nonneg_left (bound (z i) (hz i hi)) (hw i hi)
  linarith
theorem dust (v d a b : ℝ) :
 4*((1+a)*v+(1+b)*d)-3*((1+4*a/3)*v+(1+4*b/3)*d)=v+d := by ring
theorem radiation (u v x y a b : ℝ)
  (h : a = u*x + v) (k : b = u*y + v) (hne : x ≠ y) :
  (a-b)/(x-y)=u := by
 rw [div_eq_iff (sub_ne_zero.mpr hne), h, k]
 ring
#print axioms eliminate
#print axioms closure
#print axioms ratio
#print axioms leakage
#print axioms drivenNull
#print axioms tangent
#print axioms bound
#print axioms spectral
#print axioms dust
#print axioms radiation
end Echo
