import Std
namespace Spin
-- A strict increase cannot telescope around a putative phase-bearing loop.
theorem noLoop (i j k l : Nat) (h₁ : i < j) (h₂ : j ≤ k) (h₃ : k ≤ l) : ¬ l ≤ i := by omega

-- Any term in a triangular determinant has a nonnegative displacement at
-- each row. A permutation has total displacement zero.
theorem displacements (xs : List Nat) (h : xs.sum = 0) : ∀ n ∈ xs, n = 0 := by
  induction xs with
  | nil => simp
  | cons a ys ih =>
    simp only [List.sum_cons] at h
    intro n hn
    rcases List.mem_cons.mp hn with hn | hn
    · omega
    · exact ih (by omega) n hn

-- A unit-contact CAR Gram factor permits row norm squared at most one.
-- Integer statement after clearing denominators of a rational witness.
theorem rowObstruction (norm defect den : Int) (p : 0 ≤ defect)
    (h : norm + defect = den) : ¬ den < norm := by omega

theorem families (n : Int) :
  (6 - 12 + 6 - 6 + 6)*n = 0 ∧ (6 - 192 + 24 - 54 + 216)*n = 0 ∧
  (2 - 4 + 2)*n = 0 ∧ (3 - 3)*n = 0 ∧ 4*n = 2*(2*n) := by
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · rw [show (6 - 12 + 6 - 6 + 6 : Int) = 0 by decide, Int.zero_mul]
    · rw [show (6 - 192 + 24 - 54 + 216 : Int) = 0 by decide, Int.zero_mul]
    · rw [show (2 - 4 + 2 : Int) = 0 by decide, Int.zero_mul]
    · rw [show (3 - 3 : Int) = 0 by decide, Int.zero_mul]
    · omega

#print axioms displacements
#print axioms rowObstruction
#print axioms families
end Spin
