import Mathlib
noncomputable section
namespace L393

theorem count {α : Type} [DecidableEq α] (μ : Finset α → ℝ)
    (zero : μ ∅ = 0) (unit : ∀ i, μ {i} = 1)
    (add : ∀ s t, Disjoint s t → μ (s ∪ t) = μ s + μ t) (s : Finset α) :
    μ s = (s.card : ℝ) := by
  induction s using Finset.induction_on with
  | empty => simp [zero]
  | @insert x s hx ih =>
    have h := add {x} s (Finset.disjoint_singleton_left.mpr hx)
    have e : ({x} : Finset α) ∪ s = insert x s := by ext i; simp
    rw [e, unit, ih] at h
    rw [h, Finset.card_insert_of_notMem hx]
    push_cast
    ring

theorem cross (a b c : ℝ) (u : a=1) (v : c=1) (pair : a+2*b+c=2) :
    b=0 := by linarith

theorem band (b : ℝ) (n : ℕ) :
    (1-b)*(∑ i ∈ Finset.range n, b^i) = 1-b^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
    ring

theorem block (b : ℝ) (hb : 1<b) : b < b*b := by nlinarith

theorem poleFloor {α : Type} (s : Finset α) (w m : α → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hm : ∀ i, 0 ≤ m i)
    (x y : ℝ) (hx : 0 < x) (hxy : x ≤ y) :
    1 + (∑ i ∈ s, w i * (x/(x+m i))) ≤ 1 + (∑ i ∈ s, w i * (y/(y+m i))) := by
  have hy := lt_of_lt_of_le hx hxy
  exact add_le_add le_rfl (by
    apply Finset.sum_le_sum
    intro i _
    apply mul_le_mul_of_nonneg_left _ (hw i)
    rw [div_le_div_iff₀ (by linarith [hm i]) (by linarith [hm i])]
    nlinarith [mul_le_mul_of_nonneg_right hxy (hm i)])

theorem energy (f b : ℝ) (hf : 0 ≤ f) (hb : 0 ≤ b) (h : b ≤ 1) :
    0 ≤ b*f ∧ 0 ≤ (1-b)*f ∧ (1-b)*f+b*f=f := by
  exact ⟨mul_nonneg hb hf, mul_nonneg (by linarith) hf, by ring⟩

theorem sign (k m n : ℝ) (hk : 0 ≤ k) (hm : 0 < m) (hn : 0 ≤ n) :
    -(3*k*n/m) ≤ 0 := neg_nonpos.mpr (by positivity)

theorem tie {α : Type} (s : Finset α) (p q : α → ℝ)
    (h : ∀ i ∈ s, p i=q i) : (∑ i ∈ s, p i)=(∑ i ∈ s, q i) :=
  Finset.sum_congr rfl h

def traceP (g : ℝ) := g-1/g
theorem shells :
    (15:ℝ)+6=20+1 ∧ (15:ℝ)+6*2=20*(9/8)+9/2 ∧
    15*traceP 1+6*traceP 2=9 ∧ 20*traceP (9/8)+traceP (9/2)=9 ∧
    15*traceP 1^2+6*traceP 2^2 ≠ 20*traceP (9/8)^2+traceP (9/2)^2 := by
  norm_num [traceP]

#print axioms count
#print axioms cross
#print axioms band
#print axioms block
#print axioms poleFloor
#print axioms energy
#print axioms sign
#print axioms tie
#print axioms shells
end L393
