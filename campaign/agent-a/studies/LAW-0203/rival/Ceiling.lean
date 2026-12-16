import Std
namespace Ceiling
-- All entries after clearing a common positive denominator.
theorem nonnegativeSum (xs : List Int) (h : ∀ x ∈ xs, 0 ≤ x) :
    0 ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have p := h a (by simp)
    have q := ih (by intro x hx; exact h x (by simp [hx]))
    rw [List.sum_cons]
    omega

-- Deficits from the photon squared speed, one per diagonal element.
theorem diagonal (xs : List Int) (h : ∀ x ∈ xs, 0 ≤ x) (t : xs.sum = 0) :
    ∀ x ∈ xs, x = 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have p := h a (by simp)
    have q : ∀ x ∈ xs, 0 ≤ x := by intro x hx; exact h x (by simp [hx])
    have r := nonnegativeSum xs q
    rw [List.sum_cons] at t
    intro x hx
    rcases List.mem_cons.mp hx with f | f
    · omega
    · exact ih q (by omega) x f

-- In the i,j block test both e_i + e_j and e_i - e_j.
theorem offDiagonal (a b d : Int) (ha : a=0) (hb : b=0)
    (plus : 0 ≤ a + b + d + d) (minus : 0 ≤ a + b - d - d) : d=0 := by
  omega

-- Transverse improvement for momentum k, k²=t, contraction k.v=z.
theorem improvement (z t : Int) :
    t*z - z*t = 0 := by rw [Int.mul_comm]; omega

-- Opposite signs on orthogonal unit vectors annihilate the deep pole.
theorem protect (v w a b : Int) (x : a = 0) (y : b = 0) :
    v*a-w*b=0 := by simp [x,y]
#print axioms nonnegativeSum
#print axioms diagonal
#print axioms offDiagonal
#print axioms improvement
#print axioms protect
end Ceiling
