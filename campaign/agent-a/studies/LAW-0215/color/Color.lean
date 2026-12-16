import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Routes
variable {ι : Type}
-- After center integration, the path with survived occupancy is fixed.
theorem equalEdges (a b c : ℕ) (ha : a≤1) (hb : b≤1) (hc : c≤1)
    (hz : (a+b+c)%3=0) : a=b ∧ b=c := by omega
theorem traces (a b c d : ℕ) (ha : a≤1) (hb : b≤1) (hc : c≤1)
    (hd : d≤1) (hz : (a+b)%3=(c+d)%3) : a+b=c+d := by omega
theorem pairSum (S : Finset ι) (w : ι → ℝ) :
    (∑ p ∈ S, (w p)^2)^2 = ∑ p ∈ S, ∑ q ∈ S, (w p)^2*(w q)^2 := by
  rw [sq, Finset.sum_mul]
  simp_rw [Finset.mul_sum]
theorem lower (S : Finset ι) (w : ι → ℝ) (f : ι → ι → ℝ)
    (h : ∀ i ∈ S, ∀ j ∈ S, 1 ≤ f i j) :
    (∑ p ∈ S, (w p)^2)^2 ≤ ∑ p ∈ S, ∑ q ∈ S, (w p)^2*(w q)^2 * f p q := by
  rw [pairSum]
  apply Finset.sum_le_sum
  intro p hp
  apply Finset.sum_le_sum
  intro q hq
  simpa using mul_le_mul_of_nonneg_left (h p hp q hq) (mul_nonneg (sq_nonneg (w p)) (sq_nonneg (w q)))
-- Even and odd terminal permutations after n choices.
def step (c : ℝ) : ℕ → ℝ × ℝ
| 0 => (1,0)
| n+1 => let p := step c n; (p.1+c*p.2, p.2+c*p.1)
theorem signs (c : ℝ) (n : ℕ) :
    (step c n).1 + (step c n).2 = (1+c)^n ∧
    (step c n).1 - (step c n).2 = (1-c)^n := by
  induction n with
  | zero => simp [step]
  | succ n ih =>
    simp only [step, pow_succ]
    rw [← ih.1, ← ih.2]
    constructor <;> ring
theorem full (c : ℝ) (k : ℕ) :
    (step c (k+1)).1 = ((1+c)^(k+1)+(1-c)^(k+1))/2 := by
  have ⟨h,g⟩ := signs c (k+1)
  linarith
theorem floor (c : ℝ) (hc : 0 ≤ c) (n : ℕ) :
    1 ≤ (step c n).1 ∧ 0 ≤ (step c n).2 := by
  induction n with
  | zero => simp [step]
  | succ n ih =>
    simp only [step]
    constructor <;> nlinarith [mul_nonneg hc ih.2,mul_nonneg hc (show 0 ≤ (step c n).1 by linarith [ih.1])]
#print axioms equalEdges
#print axioms traces
#print axioms pairSum
#print axioms lower
#print axioms signs
#print axioms full
#print axioms floor
end Routes
