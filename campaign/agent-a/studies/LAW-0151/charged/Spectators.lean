import Std

namespace Spectators

-- a,b,c,d are the four mesons named in the note. Clearing the two
-- normalizations gives 3ac=2bd after contraction with C7.
theorem missingRow {F : Type} [Zero F] [Mul F]
    (nonzero : ∀ x y : F, x ≠ 0 → y ≠ 0 → x*y ≠ 0)
    (two three a b c d : F) (char3 : three ≠ 0)
    (timesZero : ∀ x : F, x*0 = 0) (zeroTimes : ∀ x : F, 0*x = 0)
    (f21 : b ≠ 0 → c = 0 ∧ d = 0)
    (f14 : d ≠ 0 → a = 0 ∧ b = 0)
    (f7 : three * (a*c) = two * (b*d)) :
    (a = 0 ∧ b = 0) ∨ (c = 0 ∧ d = 0) := by
  by_cases h : b = 0
  · by_cases g : d = 0
    · by_cases i : a = 0
      · exact Or.inl ⟨i,h⟩
      · by_cases j : c = 0
        · exact Or.inr ⟨j,g⟩
        · rw [h, zeroTimes, timesZero] at f7
          exact False.elim (nonzero _ _ char3 (nonzero _ _ i j) f7)
    · exact Or.inl (f14 g)
  · exact Or.inr (f21 h)

theorem colorBound (q u d b : Int) (q0 : q = 4) (u0 : u = 4)
    (down : 0 ≤ d) (beta : b = -3+2*q+u+d) : 8 ≤ q+u+d ∧ 9 ≤ b := by
  omega

#print axioms missingRow
#print axioms colorBound
end Spectators
