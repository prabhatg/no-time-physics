import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
namespace Closure
open Finset
variable {ι α : Type} [Fintype ι]

theorem two_sources (x y p q a b : ℝ) (nz : q≠0) (h0 : a=b)
    (h1 : a+q*x*p=b+q*p*y) : x*p=p*y := by
  apply mul_left_cancel₀ nz
  linear_combination h1-h0

-- A projector commuting with separating diagonal records and fixing
-- one full-support vector must be the identity, even in a degenerate spectrum.
theorem identity [DecidableEq ι] (P : ι → ι → ℝ) (d : α → ι → ℝ) (v : ι → ℝ)
    (support : ∀ i,v i≠0) (fix : ∀ i, ∑ j,P i j*v j=v i)
    (sep : ∀ i j,i≠j → ∃ a,d a i≠d a j)
    (comm : ∀ a i j,d a i*P i j=P i j*d a j) (i j : ι) :
    P i j = if i=j then 1 else 0 := by
  have zero : ∀ l k,l≠k → P l k=0 := by
    intro l k ne
    obtain ⟨a,ha⟩ := sep l k ne
    by_cases h : P l k=0
    · exact h
    exfalso
    exact ha (mul_right_cancel₀ h ((comm a l k).trans (mul_comm _ _)))
  split
  next h =>
    subst j
    have hv := fix i
    rw [sum_eq_single i] at hv
    · apply mul_right_cancel₀ (support i)
      rwa [one_mul]
    · intro b _ h
      rw [zero i b (Ne.symm h),zero_mul]
    · simp
  next h => exact zero i j h

theorem capture (e x y : ℝ) (p : e=x+y) (q : x=e) : y=0 := by linarith

theorem marginal (x y : ℝ) (h : x^2+y^2=x) (k : x=1) : y=0 := by
  subst x
  nlinarith [sq_nonneg y]

-- Projecting each microscopic outcome keeps its probability.
theorem frame [DecidableEq α] (U : ι → α → ℝ) [Fintype α]
    (orth : ∀ i j, ∑ x,U x i * U x j = if i=j then 1 else 0)
    (v : α → ℝ) :
    ∑ x,(∑ i,U x i * v i)^2 = ∑ i,(v i)^2 := by
  simp only [pow_two, sum_mul, mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  have step : ∀ j, (∑ x,U x j * v j * (U x i * v i)) =
      (if i=j then 1 else 0) * (v i*v j) := by
    intro j
    rw [←orth i j,sum_mul]
    apply sum_congr rfl
    intro x _
    ring
  simp_rw [step]
  simp

theorem splitPole (a b c d x y : ℝ) (h : d*x=c) (k : y=a-b*x) :
    d*y=d*a-b*c := by rw [k,←h];ring
end Closure
#print axioms Closure.two_sources
#print axioms Closure.identity
#print axioms Closure.capture
#print axioms Closure.marginal
#print axioms Closure.frame
#print axioms Closure.splitPole
