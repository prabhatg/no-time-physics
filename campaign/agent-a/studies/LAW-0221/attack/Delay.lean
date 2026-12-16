import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Real Finset
namespace Delay

-- Two distinct events of one hard layer cannot have a small timelike chord.
theorem forbidden (a b ell s : ℝ) (hab : a*b ≤ 4) (he : 1 ≤ ell)
    (hs : 0 ≤ s) (ht : s < 1/2) : a*b*s < 2*ell^2 := by
  have h := mul_le_mul_of_nonneg_right hab hs
  nlinarith

-- log toll of one topologically sorted row, later mass p, row mass w.
theorem toll (w p d : ℝ) (hw : 0 ≤ w) (hd : 0 < d) (hp : d ≤ p) :
    log (p+w) - log p ≤ w/d := by
  have h : 0 < p := hd.trans_le hp
  have z : 0 < p+w := by positivity
  rw [← log_div z.ne' h.ne']
  apply (log_le_sub_one_of_pos (div_pos z h)).trans
  calc
    (p+w)/p - 1 = w/p := by rw [add_div, div_self h.ne']; ring
    _ ≤ w/d := div_le_div_of_nonneg_left hw hd hp

theorem sorted (w p d : ℕ → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hd : ∀ i, 0 < d i) (hp : ∀ i, d i ≤ p i)
    (h : ∀ i, p (i+1) = p i + w i) (n : ℕ) :
    log (p n) - log (p 0) ≤ ∑ i ∈ range n, w i / d i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, h]
    linarith [toll _ _ _ (hw n) (hd n) (hp n)]

-- Weighted coordinates are absorbed into A by conjugation with sqrt(Palm mass).
variable {ι : Type} [Fintype ι]
noncomputable def step (A : ι → ι → ℝ) (g : ι → ℝ) (i : ι) := ∑ j, A i j * g j

theorem shrink (A : ι → ι → ℝ) (g : ι → ℝ)
    (cost : ∑ i, ∑ j, (A i j)^2 ≤ 1/4) :
    ∑ i, (step A g i)^2 ≤ 1/4 * ∑ j, (g j)^2 := by
  calc
    _ ≤ ∑ i, (∑ j, (A i j)^2) * (∑ j, (g j)^2) := by
      apply sum_le_sum
      intro i _
      exact sum_mul_sq_le_sq_mul_sq univ (A i) g
    _ = (∑ i, ∑ j, (A i j)^2) * ∑ j, (g j)^2 := by rw [sum_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right cost (sum_nonneg fun j _ => sq_nonneg _)

theorem decay (A : ι → ι → ℝ) (g : ι → ℝ)
    (hg : ∑ i, (g i)^2 ≤ 1) (cost : ∑ i, ∑ j, (A i j)^2 ≤ 1/4) (n : ℕ) :
    (∑ i, g i * ((step A)^[n] g) i)^2 ≤ (1/4:ℝ)^n := by
  have h : ∑ i, (((step A)^[n] g) i)^2 ≤ (1/4:ℝ)^n := by
    induction n with
    | zero => simpa
    | succ n ih =>
      rw [Function.iterate_succ_apply', pow_succ']
      exact (shrink _ _ cost).trans (mul_le_mul_of_nonneg_left ih (by norm_num))
  apply (sum_mul_sq_le_sq_mul_sq univ g ((step A)^[n] g)).trans
  exact (mul_le_mul hg h (sum_nonneg fun i _ => sq_nonneg _) (by norm_num)).trans_eq (one_mul _)

theorem headDiscount (δ : ℝ) (h : 0 ≤ δ) (h1 : δ ≤ 1)
    (k N : ℕ) (hk : k ≤ N) : δ^N ≤ δ^k :=
  pow_le_pow_of_le_one h h1 hk

theorem traffic (p lost recycled : ℝ) (h : p = lost + (1-p) + recycled) :
    lost + recycled = 2*p-1 := by linarith

-- Piecewise routing for a timelike arrival of index k+1.
def dest (i k : ℕ) := 2*k + 1 + i%2

theorem fresh (i j : ℕ) : dest i j ≠ i := by unfold dest; omega
theorem distinct (i j k : ℕ) (h : j < k) : dest i j < dest i k := by unfold dest; omega
theorem shift (i j : ℕ) : dest i (j+1) = dest i j + 2 := by unfold dest; omega
theorem growth (i j : ℕ) : (dest i j)^3 ≤ 8*(j+1)^3 := by
  have h : dest i j ≤ 2*(j+1) := by unfold dest; omega
  calc
    _ ≤ (2*(j+1))^3 := Nat.pow_le_pow_left h _
    _ = _ := by ring

#print axioms forbidden
#print axioms toll
#print axioms sorted
#print axioms shrink
#print axioms decay
#print axioms headDiscount
#print axioms traffic
#print axioms fresh
#print axioms distinct
#print axioms shift
#print axioms growth
end Delay
