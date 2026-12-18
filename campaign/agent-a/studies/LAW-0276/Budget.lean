import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Budget
-- The fractional vacuum relative to ordinary F, denoted r, has Omega=r/(1+r).
theorem target (r : ℝ) (hx : 0 < 1+r) (hit : 65/100 ≤ r/(1+r)) :
    95/100 < r := by
  rw [le_div_iff₀ hx] at hit
  linarith
-- Growth requirement for a fixed beta with favorable response coefficient.
theorem gain (β c g : ℝ) (hb : β ≤ 784/100000) (hc : c ≤ 2726/1000)
    (hg : 0 ≤ g) (pc : 0 ≤ c) (req : 3/10 ≤ β*c*g) : 14 < g := by
  have b : β*c ≤ 784/100000 * (2726/1000) := by
    nlinarith [mul_le_mul_of_nonneg_right hb pc]
  linarith [mul_le_mul_of_nonneg_right b hg]
-- z bounds |S|/sqrt(V). f contains 1/(3 H_B² sqrt(V)).
theorem exit_excursion (β f z : ℝ) (hb : β ≤ 784/100000)
    (hf : f ≤ 2824/1000 * (195/100)) (pf : 0 ≤ f) (pz : 0 ≤ z)
    (exitHit : 95/100 ≤ β*f*z) : 22 < z := by
  have b : β*f ≤ 784/100000 * (2824/1000 * (195/100)) := by
    nlinarith [mul_le_mul_of_nonneg_right hb pf]
  linarith [mul_le_mul_of_nonneg_right b pz]
-- Abstract finite union from a subadditive probability functional.
theorem union_sum {α : Type} (P : Set α → ℝ) (e : P ∅ = 0)
    (sub : ∀ A B, P (A ∪ B) ≤ P A + P B) (s : ℕ → Set α)
    (c : ℝ) (bound : ∀ i, P (s i) ≤ c) (n : ℕ) :
    P {x | ∃ i : ℕ, i < n ∧ x ∈ s i} ≤ (n:ℝ)*c := by
  induction n with
  | zero =>
    have eq : {x | ∃ i : ℕ, i < 0 ∧ x ∈ s i} = ∅ := by simp
    simp [eq,e]
  | succ n ih =>
    have eq : {x | ∃ i : ℕ, i < n+1 ∧ x ∈ s i} =
        {x | ∃ i : ℕ, i < n ∧ x ∈ s i} ∪ s n := by
      ext x
      constructor
      · rintro ⟨i,h,hi⟩
        rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ h) with l|l
        · exact Or.inl ⟨i,l,hi⟩
        · exact Or.inr (l ▸ hi)
      · rintro (⟨i,h,hi⟩|h)
        · exact ⟨i,Nat.lt_succ_of_lt h,hi⟩
        · exact ⟨n,Nat.lt_succ_self n,h⟩
    rw [eq,Nat.cast_succ]
    apply (sub _ _).trans
    linarith [bound n]
theorem tail (p : ℝ) (hp : p ≤ 22000*(13/10^105 : ℝ)) :
    p < 3/10^100 := by linarith
-- Retarded off-diagonal layer convolution, with a single nonlocality scale.
def pair (e : ℝ) := (1-e)^2-18*e*(1-e)+16*e^2
theorem diamond (e a b : ℝ) :
    pair e*a+2*b-2*((1-10*e)*a+b)+a=35*e^2*a := by unfold pair; ring
theorem impossible (e a b : ℝ) (he : 0<e) (link : a=1)
    (chain : (1-10*e)*a+b=1) (vee : pair e*a+2*b=1) : False := by
  have h := diamond e a b
  rw [vee,chain,link] at h
  nlinarith
theorem two (v : ℝ) (p : 0 ≤ v) (h : v ≤ 1) :
    2*(1+v+v^2) ≤ 3*(1+v) := by nlinarith
theorem monotone_loss (e b : ℝ) (h : b ≤ 3*e/2) :
    (1-10*e)+b ≤ 1-17*e/2 := by linarith
theorem compensated (v J : ℝ) :
    ((v+J)^2+(-v+J)^2)/2-v^2=J^2 := by ring
theorem nodal (s : ℝ) :
    4*(1/4:ℝ)*(1/4-1)*s/2= -3*s/8 ∧
    4*(1/4:ℝ)*(1/4+1)*s/2=5*s/8 := by
  constructor <;> ring
end Budget
#print axioms Budget.target
#print axioms Budget.gain
#print axioms Budget.exit_excursion
#print axioms Budget.union_sum
#print axioms Budget.tail
#print axioms Budget.diamond
#print axioms Budget.impossible
#print axioms Budget.two
#print axioms Budget.monotone_loss
#print axioms Budget.compensated
#print axioms Budget.nodal
