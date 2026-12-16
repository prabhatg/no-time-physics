import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
namespace Bath
-- Equality of measured occupations converts to equality of log ratios.
theorem read (s r gap b q : ℝ) (_hs : 0 < s) (hr : 0 < r)
    (hg : 0 < gap) (hq : 0 < q) :
    (-Real.log (Real.exp (-(b*r*gap)))) /
    (-Real.log (Real.exp (-(q*r*gap/s)))) = b*s/q := by
  rw [Real.log_exp, Real.log_exp, neg_neg, neg_neg]
  field_simp; ring
theorem gauge (b q g t : ℝ) (ht : 0 < t) :
    b/t*(t*g) = b*g ∧ q/t*(t*g) = q*g := by
  constructor <;> field_simp <;> ring
-- Ratio of successive factors in a sample without replacement.
theorem falling (k n j : ℝ) (hj : 0 ≤ j)
    (h : k ≤ n) (hn : j < n) : (k-j)/(n-j) ≤ k/n := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [mul_le_mul_of_nonneg_right h hj]
-- Hypergeometric covariance for the thermal shell's nonvacuum bits.
theorem covariance (K U : ℝ) (hK : 0 < K) (hu : K < U) (h : 1 < U) :
    K*(K-1)/(U*(U-1)) - (K/U)^2 =
      -(K/U)*(1-K/U)/(U-1) := by
  have hu0 : 0 < U := by linarith
  have hm : 0 < U-1 := by linarith
  field_simp
  ring
-- Averaging per site instead of pooling frequencies.
theorem aggregate (f : List ℝ) (l u : ℝ) (h : ∀ x ∈ f, l ≤ x ∧ x ≤ u) :
    f.length*l ≤ f.sum ∧ f.sum ≤ f.length*u := by
  induction f with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨a,b⟩ := h x (by simp)
    obtain ⟨c,d⟩ := ih (fun y hy => h y (by simp [hy]))
    simp only [List.length_cons, Nat.cast_add, Nat.cast_one, List.sum_cons]
    constructor <;> linarith
#print axioms read
#print axioms gauge
#print axioms falling
#print axioms covariance
#print axioms aggregate
end Bath
