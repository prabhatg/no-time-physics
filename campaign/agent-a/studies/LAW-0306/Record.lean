import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace RecordTest
open Finset
-- The real and imaginary components of the contracted vector are x,y.
theorem positive {H V : Type} [Fintype H] [Fintype V] (x y : H → V → ℝ) :
    0 ≤ ∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k) := by
  have h : (∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k)) =
      ∑ k, ((∑ i, x i k)^2+(∑ j, y j k)^2) := by
    simp only [pow_two, sum_add_distrib, sum_mul, mul_sum]
    congr 1
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, x i k * x j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, y i k * y j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
  rw [h]
  exact sum_nonneg (fun _ _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
theorem rankOne (x y a b : ℝ) (h : x*a+y*b=0) (g : y*a-x*b=0) :
    x^2+y^2=0 ∨ a^2+b^2=0 := by
  apply mul_eq_zero.mp
  linear_combination (x*a+y*b)*h + (y*a-x*b)*g
theorem obstruction (t u v : ℝ) (h : u=3*t) (g : v=6*t) (p : u+v= -t) : t=0 := by linarith
theorem split (n v p : ℝ) (h : 0<n) (a : 2≤p) (b : 1≤n)
    (c : 0≤n*(v-p)+p) : 2*(1-1/n)≤v := by
  have z := mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr a)
  apply (mul_le_mul_left h).mp
  have u : n*(2*(1-1/n))=2*(n-1) := by field_simp
  rw [u]; nlinarith
theorem ports (k : ℝ) (h : 0<k) :
    4*((1/2+9/(16*k))-15/(16*k))=2-3/(2*k) := by field_simp;ring
theorem sj (a m b : ℝ) (h : a^2=1+2*m) (g : b^2=a) (p : 0<b) :
    (2*(1/(2*b)))^4*(1+2*m)=1 := by rw [←h,←g];field_simp; ring
theorem variance (n : ℝ) (h : 1<n) :
    (2*(1/10)*(9/10)+4*(n-2)*(1/100))/(n*(n-1))=(2*n+5)/(50*n*(n-1)) := by
  have hp : 0<n := by linarith
  have hu : 0<n-1 := by linarith
  field_simp
  ring
end RecordTest
#print axioms RecordTest.positive
#print axioms RecordTest.rankOne
#print axioms RecordTest.obstruction
#print axioms RecordTest.split
#print axioms RecordTest.ports
#print axioms RecordTest.sj
#print axioms RecordTest.variance
