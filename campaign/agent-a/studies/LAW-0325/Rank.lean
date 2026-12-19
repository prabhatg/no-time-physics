import Mathlib.Algebra.GeomSum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset
namespace Rank
noncomputable def H (n : ℕ) : ℝ := ∑ j ∈ range n, 1/((j:ℝ)+1)
noncomputable def expected (n : ℕ) (f : ℕ → ℕ → ℝ) :=
  ∑ j ∈ range n,(∑ r ∈ range (j+1),f j r)/((j:ℝ)+1)

theorem rankMean (j k : ℕ) (hk : 0 < (k:ℝ)) (f : ℕ → ℝ) :
    (∑ r ∈ range (j+1),(k:ℝ)*f r)/(k*((j:ℝ)+1)) =
    (∑ r ∈ range (j+1),f r)/((j:ℝ)+1) := by
  rw [← mul_sum]
  field_simp
  ring

theorem exactSum (n : ℕ) (f : ℕ → ℝ) :
    expected n (fun _ r => f r) = ∑ r ∈ range n,f r*(H n-H r) := by
  induction n with
  | zero => simp [expected]
  | succ n ih =>
    unfold expected at *
    rw [sum_range_succ,ih,sum_range_succ (fun r => f r*(H (n+1)-H r)) n]
    have h : H (n+1)=H n+1/((n:ℝ)+1) := by unfold H; rw [sum_range_succ]
    have eq (r : ℕ) : f r*(H (n+1)-H r)=
        f r*(H n-H r)+f r*(1/((n:ℝ)+1)) := by rw [h]; ring
    simp_rw [eq]
    rw [sum_add_distrib,← sum_mul,sum_range_succ (fun i => f i) n]
    ring

theorem cap (q : ℝ) (h : 0 ≤ q) (b : q<1) (n : ℕ) :
    (∑ r ∈ range n,q^r) ≤ 1/(1-q) := by
  rw [le_div_iff₀ (by linarith : 0<1-q)]
  have g := geom_sum_mul q n
  nlinarith only [g,pow_nonneg h n]

theorem exclude (q : ℝ) (h : 0≤q) (b : q<1) (n : ℕ) (f : ℕ → ℕ → ℝ)
    (bd : ∀ j r : ℕ, r≤j → f j r ≤ q^r) :
    expected n f ≤ (1/(1-q))*H n := by
  unfold expected H
  rw [mul_sum]
  apply sum_le_sum
  intro j _
  rw [← mul_div_assoc,mul_one]
  apply div_le_div_of_nonneg_right _ (by positivity)
  exact le_trans (sum_le_sum fun r hr => bd j r (Nat.le_of_lt_succ (mem_range.mp hr))) (cap q h b _)

theorem constant (p : ℝ) (n : ℕ) : expected n (fun _ _ => p) = (n:ℝ)*p := by
  have eq (j : ℕ) : (∑ _ ∈ range (j+1),p)/((j:ℝ)+1)=p := by
    simp only [sum_const,card_range,nsmul_eq_mul,Nat.cast_add,Nat.cast_one]
    field_simp
  unfold expected
  simp_rw [eq]
  simp
theorem envelope (B : ℝ) (n : ℕ) (f : ℕ → ℕ → ℝ)
    (bd : ∀ j : ℕ, (∑ r ∈ range (j+1), f j r) ≤ B) :
    expected n f ≤ B*H n := by
  unfold expected H
  rw [mul_sum]
  apply sum_le_sum
  intro j _
  rw [← mul_div_assoc,mul_one]
  exact div_le_div_of_nonneg_right (bd j) (by positivity)
end Rank
#print axioms Rank.rankMean
#print axioms Rank.exactSum
#print axioms Rank.cap
#print axioms Rank.exclude
#print axioms Rank.constant
#print axioms Rank.envelope
