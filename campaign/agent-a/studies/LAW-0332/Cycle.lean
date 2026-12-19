import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Cycle
variable (a b c d k u v s t : ℝ)
theorem arm (h : a^2+b^2=c^2+d^2) :
    (a-c)^2+(b-d)^2=4*(a^2+b^2-(((a+c)/2)^2+((b+d)/2)^2)) := by
  linear_combination -2*h
theorem rotate (g : u^2+v^2=1) :
    (a*u-b*v)^2+(a*v+b*u)^2=a^2+b^2 := by
  linear_combination (a^2+b^2)*g
variable {ι : Type} (F : Finset ι) (p X Y Z : ι → ℝ)
theorem sum_rule (h : ∀ i ∈ F, Z i=4*(X i-Y i)) :
    (∑ i ∈ F,p i*Z i)=4*((k+∑ i ∈ F,p i*X i)-(k+∑ i ∈ F,p i*Y i)) := by
  rw [add_sub_add_left_eq_sub,←Finset.sum_sub_distrib,Finset.mul_sum]
  exact Finset.sum_congr rfl fun i hi => by rw [h i hi];ring
theorem telescope (K C : ℕ → ℝ) (h : ∀ n, C n=4*(K n-K (n+1))) (n : ℕ) :
    K n=K 0-(∑ i ∈ Finset.range n,C i)/4 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,h n]
    linarith
theorem estimate (K C : ℕ → ℝ) (h : ∀ n, C n=4*(K n-K (n+1)))
    (n : ℕ) (f : k≤K n) (b0 : K 0≤a+s)
    (bc : b-t≤∑ i ∈ Finset.range n,C i)
    (e : a+s-(b-t)/4<0) : k<0 := by
  rw [telescope K C h n] at f
  linarith
theorem error_budget (u0 : a≤b+s) (u1 : c-t≤d) :
    a-d/4≤b-c/4+s+t/4 := by linarith
theorem low_gap (x y : ℝ) (hx : 0<x) (hy : x≤y) :
    x^2/(y^2+x^2)≤1/2 := by
  have d : 0<y^2+x^2 := by positivity
  rw [div_le_iff₀ d]
  nlinarith
end Cycle
#print axioms Cycle.arm
#print axioms Cycle.rotate
#print axioms Cycle.sum_rule
#print axioms Cycle.telescope
#print axioms Cycle.estimate
#print axioms Cycle.error_budget
#print axioms Cycle.low_gap
