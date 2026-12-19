import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Data.Finset.Max
namespace Mesh
variable {ι : Type} [Fintype ι]
def read (l r : ι → ι) (a : ι → ℝ) (i : ι) :=
  (a i*(a i+a (l i)))*(a i*(a i+a (r i)))

omit [Fintype ι] in
theorem no_peak (l r : ι → ι) (a b : ι → ℝ)
    (ha : ∀ i, 0<a i) (hb : ∀ i, 0<b i) (same : read l r a = read l r b)
    (i : ι) (peak : b i<a i) (rev : ∀ j, b j/a j ≤ a i/b i) : False := by
  have bigger (j : ι) : b i*(b i+b j)<a i*(a i+a j) := by
    have g := (div_le_div_iff₀ (ha j) (hb i)).mp (rev j)
    nlinarith [ha i,hb i]
  have h1 := bigger (l i)
  have h2 := bigger (r i)
  have h : read l r b i < read l r a i := by
    unfold read
    exact mul_lt_mul h1 h2.le (mul_pos (hb _) (add_pos (hb _) (hb _)))
      (mul_pos (ha _) (add_pos (ha _) (ha _))).le
  exact h.ne (congrFun same.symm i)

theorem unique (l r : ι → ι) (a b : ι → ℝ)
    (ha : ∀ i, 0<a i) (hb : ∀ i, 0<b i) (same : read l r a = read l r b) : a=b := by
  classical
  funext i
  let f := fun j => max (a j/b j) (b j/a j)
  obtain ⟨k,_,top⟩ := Finset.exists_max_image Finset.univ f ⟨i,Finset.mem_univ i⟩
  have high (j : ι) : f j ≤ f k := top j (Finset.mem_univ j)
  have cap : f k ≤ 1 := by
    by_contra! h
    unfold f at h
    rcases le_total (b k/a k) (a k/b k) with u|u
    · rw [max_eq_left u] at h
      apply no_peak l r a b ha hb same k ((one_lt_div (hb k)).mp h)
      intro j
      have hh := high j
      unfold f at hh
      rw [max_eq_left u] at hh
      exact (max_le_iff.mp hh).2
    · rw [max_eq_right u] at h
      apply no_peak l r b a hb ha same.symm k ((one_lt_div (ha k)).mp h)
      intro j
      have hh := high j
      unfold f at hh
      rw [max_eq_right u] at hh
      exact (max_le_iff.mp hh).1
  have both := max_le_iff.mp ((high i).trans cap)
  exact le_antisymm ((div_le_one (hb i)).mp both.1) ((div_le_one (ha i)).mp both.2)
end Mesh
#print axioms Mesh.no_peak
#print axioms Mesh.unique
