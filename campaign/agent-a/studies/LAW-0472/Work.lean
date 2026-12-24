import Mathlib

namespace L472
-- Each activated edge is a binary wire. A NOT on the closing edge
-- is incompatible with any length of transparent path.
theorem path {α : Type} (step : α → α → Prop) (bit : α → Bool)
    (copy : ∀ i j, step i j → bit i = bit j) {i j : α}
    (p : Relation.ReflTransGen step i j) : bit i = bit j := by
  induction p with
  | refl => rfl
  | tail _ h ih => exact ih.trans (copy _ _ h)

theorem feedback {α : Type} (step : α → α → Prop) (bit : α → Bool)
    (copy : ∀ i j, step i j → bit i = bit j) {i j : α}
    (p : Relation.ReflTransGen step i j) (close : bit i = (!bit j)) : False := by
  have h : bit j = (!bit j) := (path step bit copy p).symm.trans close
  cases hj : bit j <;> simp [hj] at h

-- Abstract peeling criterion. T lists interaction terms with their
-- active outgoing ports O and other required ports I.
variable {α β : Type} [DecidableEq α]
def sink (I O : β → Finset α) (s : Finset α) (k : α) : Prop :=
  ∀ t, I t ⊆ s → O t ⊆ s → k ∉ O t

inductive Ordered (I O : β → Finset α) : Finset α → Prop where
  | empty : Ordered I O ∅
  | add (s : Finset α) (k : α) (hk : k ∈ s) (hs : sink I O s k)
      (rest : Ordered I O (s.erase k)) : Ordered I O s

theorem peel (I O : β → Finset α)
    (h : ∀ s : Finset α, s.Nonempty → ∃ k ∈ s, sink I O s k)
    (s : Finset α) : Ordered I O s := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    by_cases hn : s.Nonempty
    · obtain ⟨k,hk,hs⟩ := h s hn
      exact Ordered.add s k hk hs (ih _ (Finset.erase_ssubset hk))
    · rw [Finset.not_nonempty_iff_eq_empty.mp hn]
      exact Ordered.empty

theorem obstruction (I O : β → Finset α) (s : Finset α)
    (h : ¬ Ordered I O s) :
    ∃ r : Finset α, r.Nonempty ∧ ∀ k ∈ r, ∃ t, I t ⊆ r ∧ O t ⊆ r ∧ k ∈ O t := by
  by_contra! bad
  apply h
  apply peel
  intro r hr
  obtain ⟨k,hk,g⟩ := bad r hr
  exact ⟨k,hk,fun t a b => g t a b⟩

-- The three inputs having exactly one 1.
theorem three (p a b c : ℝ) (ha : a ≤ p) (hb : b ≤ 1-p) (hc : c ≤ 1) :
    a+b+c ≤ 2 := by linarith
theorem witness : (2:ℚ) < 3*(7/10) := by norm_num
theorem line (v : ℝ) (h : 3*((1+3*v)/4) ≤ 2) : v ≤ 5/9 := by linarith
theorem bias : (7/10:ℚ) - 2/3 = 1/30 := by norm_num
theorem total (r t f : ℝ) (a : r=3/20) (b : t=7/10) (c : f=0) :
    2*r+t+f=1 := by linarith

-- Row-wise witness and resampling inequality, prior to taking expectations.
theorem contrast (a b c d B C n m : ℝ) (h : b+B ≤ n) (g : c+C ≤ m) (z : 0 ≤ d) :
    a+B+C ≤ (a-b-c+d)+n+m := by linarith
theorem split (x y : ℝ) : 8*x = 4*(x-y)+4*(x+y) := by ring
theorem resample (m a b c ab ac bc abc : ℝ)
    (h : m-a-b-c+ab+ac+bc-abc=0) (p : 0 ≤ ab) (q : 0 ≤ ac) (r : 0 ≤ bc) :
    m ≤ a+b+c+abc := by linarith
theorem minBound (s a b c t : ℝ) (p : s ≤ a+t) (q : s ≤ b+t) (r : s ≤ c+t) :
    s ≤ min a (min b c) + t := by
  rw [← sub_le_iff_le_add]
  exact le_min (by linarith) (le_min (by linarith) (by linarith))
theorem expBound (x t n L : ℝ) (ht : 0 < t) (hn : 0 < n)
    (h : t*x ≤ L + 8*t^2/n) (opt : L = 8*t^2/n) :
    x ≤ 16*t/n := by
  rw [opt] at h
  have aux : t*x ≤ t*(16*t/n) := by
    calc
      _ ≤ 8*t^2/n + 8*t^2/n := h
      _ = _ := by ring
  by_contra! hbad
  exact (not_lt_of_ge aux) (mul_lt_mul_of_pos_left hbad ht)
theorem gapBound (x K n : ℝ) (hx : x ≤ 2+K/n) (h : 0 < n)
    (hg : 21/10 ≤ x) : n ≤ 10*K := by
  have t : 1/10 ≤ K/n := by linarith
  have := (le_div_iff₀ h).mp t
  linarith

-- A squared blocked product vanishes only on the union of its zero factors.
theorem blocked (a b c : ℝ) (h : (a*b*c)^2 = 0) :
    a=0 ∨ b=0 ∨ c=0 := by
  have g : a*b*c=0 := by nlinarith
  simpa [mul_eq_zero, or_assoc] using g

theorem firstMass (a b x y z t : ℝ) (h : a ≥ |x|+|y|) (k : b ≥ |z|+|t|)
    (r : 1-a-b ≥ |x+z|+|y+t|) : 2*(|y|+|z|) ≤ 1 := by
  have h1 : |z| ≤ |x+z|+|x| := by simpa using abs_sub (x+z) x
  have h2 : |y| ≤ |y+t|+|t| := by simpa using abs_sub (y+t) t
  linarith
end L472
#print axioms L472.path
#print axioms L472.feedback
#print axioms L472.peel
#print axioms L472.obstruction
#print axioms L472.three
#print axioms L472.witness
#print axioms L472.line
#print axioms L472.bias
#print axioms L472.total
#print axioms L472.contrast
#print axioms L472.split
#print axioms L472.resample
#print axioms L472.minBound
#print axioms L472.expBound
#print axioms L472.gapBound
#print axioms L472.blocked
#print axioms L472.firstMass
