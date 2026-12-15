import Std

namespace Work

-- Arbitrarily many escaping photons in any momentum monoid.
-- The only cost hypothesis is the two-mode triangle inequality.
theorem escaping {M C : Type} [Add M] [Zero M] [Add C] [Zero C] [LE C]
    (f : M → C) (hz : f 0 = 0)
    (tri : ∀ p q, f (p+q) ≤ f p + f q)
    (refl : ∀ a : C, a ≤ a)
    (trans : ∀ a b c : C, a ≤ b → b ≤ c → a ≤ c)
    (mono : ∀ a b c : C, b ≤ c → a + b ≤ a + c)
    (qs : List M) :
    f (qs.foldr (· + ·) 0) ≤ qs.foldr (fun q s => f q + s) 0 := by
  induction qs with
  | nil => simp only [List.foldr_nil,hz]; exact refl 0
  | cons q qs ih =>
    simp only [List.foldr_cons]
    exact trans _ _ _ (tri _ _) (mono _ _ _ ih)

-- Denominator-cleared finite spectral weight bound.
abbrev Atom := Int × Nat
def contribution (t : Int) (a : Atom) : Int := (t-a.1)*(a.2 : Int)
def below (t : Int) (a : Atom) : Int := if a.1 < t then a.2 else 0

theorem visible (t b : Int) (s : List Atom) (h : ∀ a ∈ s, b ≤ a.1) :
    (s.map (contribution t)).sum ≤ (t-b)*(s.map (below t)).sum := by
  induction s with
  | nil => simp
  | cons a s ih =>
    have ih' := ih (by intro c hc; exact h c (List.mem_cons_of_mem _ hc))
    have ha : b ≤ a.1 := h a (by simp)
    have step : contribution t a ≤ (t-b)*below t a := by
      unfold contribution below
      split
      · exact Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
      · have hm := Int.mul_le_mul_of_nonneg_right
            (show t-a.1 ≤ 0 by omega) (show 0 ≤ (a.2 : Int) by omega)
        simp at hm
        simpa using hm
    simp only [List.map_cons,List.sum_cons,Int.mul_add]
    exact Int.add_le_add step ih'

#print axioms escaping
#print axioms visible
end Work
