import Mathlib

noncomputable section
namespace L392

-- Each component independently, allowing returned carriers and recoil.
theorem vertex {ι : Type} [Fintype ι] (f g : ι → ℝ)
    (M R q : ℝ) :
    (M + (∑ i, (f i - g i)) - q) + (R+q) + (∑ i, g i) =
    M + R + (∑ i, f i) := by
  rw [Finset.sum_sub_distrib]
  ring

theorem stream {ι : Type} [Fintype ι] (p : Equiv.Perm ι)
    (f : ι → ℝ) (b : ℝ) :
    (∑ i, (1-b)*f (p i)) + (∑ i, b*f i) = ∑ i, f i := by
  rw [← Finset.mul_sum, ← Finset.mul_sum, Equiv.sum_comp p f]
  ring

theorem budget (f b : ℕ → ℝ) (pos : 0 ≤ f 0)
    (h : ∀ i, 0 ≤ b i ∧ b i ≤ 1)
    (recurs : ∀ i, f (i+1)=(1-b i)*f i) (n : ℕ) :
    0 ≤ f n ∧ f n ≤ f 0 ∧ f n + (∑ i ∈ Finset.range n, b i*f i)=f 0 := by
  induction n with
  | zero => simp [pos]
  | succ n ih =>
    have hb := h n
    have hp := mul_nonneg (sub_nonneg.mpr hb.2) ih.1
    have hq := mul_nonneg hb.1 ih.1
    rw [recurs, Finset.sum_range_succ]
    exact ⟨hp, by linarith [ih.2.1], by linarith [ih.2.2]⟩

theorem recoil (m q d : ℝ) (h : d^2=q*(q+2*m)) :
    ((d+q)/2-(d-q)/2=q) ∧ ((d+q)/2+(d-q)/2=d) ∧
    (m+q)^2-d^2=m^2 := by
  refine ⟨by ring,by ring,?_⟩
  linarith

theorem fixedIR (c e : ℝ) (h : c+e/4=5/4) :
    c+e/4+1/12=4/3 := by linarith

theorem freedom (c d D : ℝ) (hc : 0<c) (hd : c<d) (h : 0<D) :
    D/d-1 < D/c-1 := by
  exact sub_lt_sub_right (div_lt_div_of_pos_left h hc hd) 1

#print axioms vertex
#print axioms stream
#print axioms budget
#print axioms recoil
#print axioms fixedIR
#print axioms freedom
end L392
