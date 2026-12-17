import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Gauge
open Finset

-- x=3q, y=3H, w=mass winding per weight. Inputs: quotient and trace identities.
theorem lattice {ι : Type} (s : Finset ι) (x y w z : ι → ℤ) (A : ℤ)
    (h : ∀ i ∈ s, x i + y i = 3*z i)
    (k : (∑ i ∈ s, w i * (x i * y i)) = 0)
    (u : (∑ i ∈ s, w i * y i ^ 2) = 6*A) :
    ∃ m : ℤ, (∑ i ∈ s, w i * x i ^ 2) = 3*A+9*m := by
  refine ⟨(∑ i ∈ s, w i * z i ^ 2) - A, ?_⟩
  have d : (∑ i ∈ s, w i * x i ^ 2) + 2*(∑ i ∈ s, w i * (x i*y i)) +
      (∑ i ∈ s, w i * y i ^ 2) = 9*(∑ i ∈ s, w i * z i ^ 2) := by
    rw [mul_sum, mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i hi
    have eq := congrArg (fun r : ℤ => r^2) (h i hi)
    dsimp at eq
    linear_combination w i * eq
  rw [k,u] at d
  linarith

theorem single (P A m : ℤ) (h : P=3*A+9*m) (ha : A^2=1) :
    2*P = 9*A*(2*(m*A)) + 6*A := by
  linear_combination 2*h - 18*m*ha

theorem floor (j : ℤ) (C : ℝ) (lo : 1.88 ≤ C) (hi : C ≤ 1.96) :
    (53/75 : ℝ)^2 ≤ (2/3+2*(j:ℝ)-C)^2 := by
  rcases le_or_gt j 0 with hj | hj
  · have h : (j:ℝ) ≤ 0 := by exact_mod_cast hj
    have a : 2/3+2*(j:ℝ)-C ≤ -(53/75) := by linarith
    nlinarith
  · have b : 1 ≤ j := by omega
    have h : (1:ℝ) ≤ j := by exact_mod_cast b
    have a : 53/75 ≤ 2/3+2*(j:ℝ)-C := by linarith
    nlinarith

theorem aligned (e n b1 b2 b3 : ℝ)
    (h : 4*e = 3*b2+5*b1) (k : 4*n = 3*b3) :
    e*(3*b3) = n*(3*b2+5*b1) := by rw [← h, ← k];ring

theorem DQ (d q : ℤ) (hd : d^2=1) (hq : q^2=1) (h : (d+2*q)^2=1) :
    d+q=0 := by
  have a : (d+q)^2=0 := by nlinarith
  exact sq_eq_zero_iff.mp a

theorem triangular (a b c d : ℝ) : a*d-b*0=a*d ∧ a*d-0*c=a*d := by constructor <;> ring

theorem doublet (p q : ℝ) :
    (1/3+q)*2-(1/3-q)*2=4*q ∧ p^2=(-p)^2 := by constructor <;> ring

theorem cancel (f k x t g s : ℝ) (h : f*g=k) (r : f=x*t) :
    x*s*(t*g) = s*k := by rw [← h, r];ring

theorem productGap (a b e : ℝ) :
    a*(1+e)<b*(1-e) ↔ (a+b)*e<b-a := by constructor <;> intro h <;> nlinarith

end Gauge
#print axioms Gauge.lattice
#print axioms Gauge.single
#print axioms Gauge.floor
#print axioms Gauge.aligned
#print axioms Gauge.DQ
#print axioms Gauge.triangular
#print axioms Gauge.doublet
#print axioms Gauge.cancel
#print axioms Gauge.productGap
