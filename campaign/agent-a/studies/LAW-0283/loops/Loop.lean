import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Loop
open Finset

-- Squared Frobenius norm of a partial contraction over all shared cut indices.
theorem cut {I J K : Type} (u : Finset I) (v : Finset J) (w : Finset K)
    (f : I → J → ℝ) (g : J → K → ℝ) :
    (∑ i ∈ u, ∑ k ∈ w, (∑ j ∈ v, f i j * g j k)^2) ≤
       (∑ i ∈ u, ∑ j ∈ v, (f i j)^2) * (∑ k ∈ w, ∑ j ∈ v, (g j k)^2) := by
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  rw [mul_sum]
  apply sum_le_sum
  intro k _
  exact sum_mul_sq_le_sq_mul_sq v (f i) (fun j => g j k)

theorem close {I : Type} (s : Finset I) (a b : I → ℝ) :
    (∑ i ∈ s, a i * b i)^2 ≤ (∑ i ∈ s, (a i)^2) * (∑ i ∈ s, (b i)^2) :=
  sum_mul_sq_le_sq_mul_sq s a b

theorem localRatio {I : Type} (s : Finset I) (a : I → ℝ) (c : ℝ) :
    3*(∑ i ∈ s, a i*(1+2*c))=(∑ i ∈ s, a i*3)*(1+2*c) := by
  rw [mul_sum,sum_mul]
  apply sum_congr rfl
  intro i _
  ring

theorem current (j k : ℤ) (hj : -1 ≤ j ∧ j ≤ 1) (h : j+k=0) :
    (j=0 ∧ k=0) ∨ (j=1 ∧ k= -1) ∨ (j= -1 ∧ k=1) := by omega

theorem winding (a b c d e z : ℝ) (ha : 0 < a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (he : 0 ≤ e) (eqn : d=a+b+c*e)
    (hz : 0 < z) : 0 < d/z := by
  exact div_pos (by nlinarith [mul_nonneg hc he]) hz

theorem suppressed (n : ℕ) :
    (76:ℕ)^(2*(n+1)) < 317466^(n+1) := by
  rw [pow_mul]
  exact pow_lt_pow_left₀ (by decide : (76:ℕ)^2 < 317466) (Nat.zero_le _) (Nat.succ_ne_zero n)
theorem orientedMean (a v : ℝ) (hv : 1 ≤ v) (inc : a ≤ 8*(v-a)) :
    9*a*(v-1) ≤ 8*(v-1)*v := by
  nlinarith [mul_nonneg (show 0 ≤ 8*v-9*a by linarith) (sub_nonneg.mpr hv)]

theorem entropy (k : ℕ) (hk : k ≤ 8) : 9^k ≤ (k+1)^8 := by
  have q : ∀ i : Fin 9, 9^i.val ≤ (i.val+1)^8 := by decide
  exact q ⟨k, by omega⟩

#print axioms orientedMean
#print axioms entropy
#print axioms cut
#print axioms close
#print axioms localRatio
#print axioms current
#print axioms winding
#print axioms suppressed
end Loop
