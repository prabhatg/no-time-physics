import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Cluster
-- The analytic exponential has first been bounded by a geometric series.
theorem activity (w a : ℝ) (hw : w ≤ 1/6100)
    (ha : 0 ≤ a) (ht : a*(1-2*w) ≤ 2*w) : a ≤ 1/3000 := by
  nlinarith

theorem stationary : (1 + (1/3000:ℝ)*(7/5)^4)^120 < 7/6 := by
  norm_num

theorem step (a T : ℝ) (ha : 0 ≤ a) (ht : a ≤ 1/3000)
    (h0 : 0 ≤ T) (h : T ≤ 7/6) :
    (1 + a*(6/5*T)^4)^120 ≤ 7/6 := by
  have h1 : (6/5*T)^4 ≤ (7/5:ℝ)^4 :=
    pow_le_pow_left₀ (by linarith) (by linarith) _
  have h2 := mul_le_mul ht h1 (by positivity) (by norm_num)
  exact le_trans (pow_le_pow_left₀ (by positivity)
    (add_le_add_left h2 (1:ℝ)) _) stationary.le

theorem treeBound (a : ℝ) (T : ℕ → ℝ) (ha : 0 ≤ a) (ht : a ≤ 1/3000)
    (h0 : T 0 = 1) (p : ∀ n, 0 ≤ T n)
    (h : ∀ n, T (n+1) ≤ (1+a*(6/5*T n)^4)^120) (n : ℕ) :
    T n ≤ 7/6 := by
  induction n with
  | zero => rw [h0]; norm_num
  | succ n ih => exact le_trans (h n) (step _ _ ha ht (p n) ih)

-- z=|Z(X)|, y=|Z(X-v)| and e bounds the deleted part.
theorem deletion (z y e : ℝ) (hy : 0 < y) (hs : e ≤ y*(7/6-1))
    (hz : y-z ≤ e) : 0 < z ∧ y ≤ (6/5)*z := by
  constructor <;> linarith

theorem deleteMany (z : ℕ → ℝ) (h : ∀ i, z (i+1) ≤ 6/5*z i)
    (n : ℕ) : z n ≤ (6/5)^n*z 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ', mul_assoc]
    exact le_trans (h n) (mul_le_mul_of_nonneg_left ih (by norm_num))

theorem probe (s k : ℕ) : (6/5:ℝ)^(s+4*k) = (6/5)^s*((6/5)^4)^k := by
  rw [pow_add, pow_mul]
theorem covarianceSize :
    (2:ℝ)*256^2*(7/5)^6 = 15420489728/15625 := by norm_num

theorem separator (r : ℕ → ℝ) (h0 : r 0 = 0) (hs : ∀ k, r (k+1) ≤ r k + 1)
    (k : ℕ) : r k ≤ k := by
  induction k with
  | zero => simp [h0]
  | succ k ih => rw [Nat.cast_succ]; exact le_trans (hs k) (add_le_add_right ih _)

theorem supportLoss (d r : ℕ) (h : r ≤ d+2) :
    (2:ℝ)^r ≤ 4*2^d := by
  have h1 : (2:ℝ)^r ≤ 2^(d+2) := pow_le_pow_right₀ (by norm_num) h
  rw [pow_add] at h1
  linarith

def tail (r : ℝ) := 1696+1184*r+384*r^2+128*r^3
theorem shell (r : ℝ) :
    (2*r+1)^4-(2*r-1)^4 = tail r-tail (r+1)/2 := by
  unfold tail
  ring
theorem firstShell : tail 1 / 2 = 1696 := by norm_num [tail]

#print axioms activity
#print axioms stationary
#print axioms step
#print axioms treeBound
#print axioms deletion
#print axioms deleteMany
#print axioms probe
#print axioms covarianceSize
#print axioms separator
#print axioms supportLoss
#print axioms shell
#print axioms firstShell
end Cluster
