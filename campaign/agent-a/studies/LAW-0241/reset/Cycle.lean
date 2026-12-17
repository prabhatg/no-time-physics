import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Cycle

theorem crossCancellation {ι : Type} (s : Finset ι) (p u : ι → ℝ)
    (v : ℝ) (ht : ∑ i ∈ s, p i = 1) (hz : ∑ i ∈ s, p i*u i=0) :
    ∑ i ∈ s, p i * (v + u i)^2 = v^2 + ∑ i ∈ s, p i*(u i)^2 := by
  have h : ∑ i ∈ s, p i * (v + u i)^2 =
    ∑ i ∈ s, (p i*v^2 + p i*u i*(2*v) + p i*(u i)^2) := by
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [h, Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul, ht, hz]
  ring

theorem adaptive {ι : Type} (s : Finset ι) (p I E : ι → ℝ)
    (gap D : ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (hi : ∀ i ∈ s, gap * I i ≤ 4 * D * E i) :
    gap * (∑ i ∈ s, p i * I i) ≤ 4*D*(∑ i ∈ s, p i * E i) := by
  rw [Finset.mul_sum, Finset.mul_sum]
  exact Finset.sum_le_sum fun i h => by
    nlinarith [mul_le_mul_of_nonneg_left (hi i h) (hp i h)]

theorem coherent {ι : Type} (s : Finset ι) (x : ι → ℝ) :
    (∑ i ∈ s, x i)^2 ≤ (s.card:ℝ) * ∑ i ∈ s, (x i)^2 := by
  let a := ∑ i ∈ s, x i
  let n := (s.card:ℝ)
  have h := Finset.sum_le_sum (s := s) (f := fun i => 2*n*a*x i - a^2)
    (g := fun i => n^2*(x i)^2) (fun i _ => by
      dsimp only
      nlinarith [sq_nonneg (n*x i-a)])
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
      Finset.sum_const, nsmul_eq_mul] at h
  by_cases hz : s=∅
  · simp [hz]
  have hn : 0 < (s.card:ℝ) := by exact_mod_cast Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hz)
  apply le_of_mul_le_mul_left _ hn
  dsimp [a,n] at h
  linarith

theorem amortize (gap D E r i misses : ℝ) (hr : 0 < r) (hg : 0 ≤ gap)
    (hm : 0 ≤ misses) (hx : gap*(r*i+misses) ≤ 4*D*E) :
    gap*i ≤ 4*D*(E/r) := by
  rw [← mul_div_assoc]
  apply (le_div_iff₀ hr).mpr
  nlinarith [mul_nonneg hg hm]

#print axioms crossCancellation
#print axioms adaptive
#print axioms coherent
#print axioms amortize
end Cycle
