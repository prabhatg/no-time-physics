import Mathlib

namespace L486

-- A history is a finite list of paired ket/bra paths.
-- Each path carries an accumulated shift difference and a complex coefficient.
def score (m : ℤ → ℂ) (xs : List (ℤ × ℂ)) : ℂ :=
  (xs.map fun p => p.2 * m p.1).sum

theorem history (m t : ℤ → ℂ) (xs : List (ℤ × ℂ))
    (h : ∀ p ∈ xs, m p.1 = t p.1) : score m xs = score t xs := by
  unfold score
  congr 1
  apply List.map_congr_left
  intro p hp
  exact congrArg (fun z => p.2 * z) (h p hp)

-- Diagonal representation. The same phase label i persists through the run.
theorem mixture {ι : Type} [Fintype ι] (w : ι → ℂ) (χ : ι → ℤ → ℂ)
    (xs : List (ℤ × ℂ)) :
    score (fun k => ∑ i, w i * χ i k) xs = ∑ i, w i * score (χ i) xs := by
  induction xs with
  | nil => simp [score]
  | cons a xs ih =>
    change a.2 * (∑ i, w i * χ i a.1) + score (fun k => ∑ i, w i * χ i k) xs =
      ∑ i, w i * (a.2 * χ i a.1 + score (χ i) xs)
    rw [ih, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring

-- No alias at any reachable shift if the finite diagonalization is padded.
theorem noAlias (d k N : ℤ) (h : |d| ≤ N) (hk : |k| ≤ N)
    (L : ℤ) (hl : 2*N < L) (a : ℤ) (ha : d - k = a * L) : d = k := by
  obtain ⟨_, _⟩ := abs_le.mp h
  obtain ⟨_, _⟩ := abs_le.mp hk
  rcases lt_trichotomy a 0 with t | t | t
  · have : a * L ≤ -1 * L := mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega
  · subst a
    simp at ha
    omega
  · have : 1 * L ≤ a * L := mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega

theorem indistinguishable {ι : Type} [Fintype ι] (p q : ι → ℝ)
    (h : ∀ i, p i = q i) (test : ι → ℝ) (α : ℝ)
    (size : ∑ i, p i * test i ≤ α) : ∑ i, q i * test i ≤ α := by
  rw [← funext h]
  exact size

theorem twoPulse (v q : ℝ) (hv : v ≤ 1) (hq : q = 1/2) :
    v * q^2 / 2 ≤ 1/8 := by
  subst q
  linarith

theorem lag (q : ℝ) (d : ℕ) (hq : q = 1/2) :
    q^d * q^d = (1/4 : ℝ)^d := by
  rw [← mul_pow, hq]
  norm_num

theorem deletion (x : ℝ) (h : (2*x + x^2)/3 = x) : x = 0 ∨ x = 1 := by
  have e : x * (x - 1) = 0 := by linarith
  rcases mul_eq_zero.mp e with a | a
  · exact Or.inl a
  · exact Or.inr (by linarith)

theorem selection (x r : ℝ) (h : |x| ≤ 1) (hr : 0 ≤ r) (hmax : r ≤ 45/56) :
    0 ≤ r * (1 + 2*x/5) ∧ r * (1 + 2*x/5) ≤ 1 + x/8 := by
  obtain ⟨lo, hi⟩ := abs_le.mp h
  have u : 0 ≤ 1 + 2*x/5 := by linarith
  exact ⟨mul_nonneg hr u, (mul_le_mul_of_nonneg_right hmax u).trans (by linarith)⟩

theorem scale (E t a : ℝ) (ha : a ≠ 0) : (a*E) * (t/a) = E*t := by
  field_simp
  ring

-- An occupied coherence at displacement m requires both populations.
theorem span (p : ℕ → ℝ) (k W m : ℕ)
    (down : ∀ i, 0 < p i → k ≤ i) (up : ∀ i, 0 < p i → i+k ≤ W)
    (coh : ∃ i, 0 < p i ∧ 0 < p (i+m)) : 2*k+m ≤ W := by
  obtain ⟨i, hlo, hhi⟩ := coh
  have a := down i hlo
  have b := up (i+m) hhi
  omega

theorem reachable (k W m j i : ℕ) (room : 2*k+m ≤ W)
    (hj : j ≤ k) (lo : k ≤ i+j) (hi : i ≤ k+m+j) :
    k-j ≤ i ∧ i ≤ W ∧ i+(k-j) ≤ W := by omega

-- If both extremal tests have small failure they cannot cover the population.
theorem shortfall (down up ε : ℝ) (covered : 1 ≤ down + up)
    (hd : down ≤ ε) (hu : up ≤ ε) : 1/2 ≤ ε := by linarith

theorem returnWork (p a b w : ℝ) (energy : a+w = b+p)
    (returned : a=b) : w=p := by linarith

theorem busPhase (a b r : ℤ) : b*(r+a) - b*r = a*b := by ring

end L486
#print axioms L486.history
#print axioms L486.mixture
#print axioms L486.noAlias
#print axioms L486.indistinguishable
#print axioms L486.twoPulse
#print axioms L486.lag
#print axioms L486.deletion
#print axioms L486.selection
#print axioms L486.scale
#print axioms L486.span
#print axioms L486.reachable
#print axioms L486.shortfall
#print axioms L486.returnWork
#print axioms L486.busPhase
