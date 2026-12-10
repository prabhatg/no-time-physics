import Std
namespace Reach

/- LAW-0043. Scalar consequences of the stipulated spin decomposition.
   Slot counts are 5 and 6. The useful sectors have masses 2/5 and 3/20.
   Their unit multiplicity states have Gram matrices with off-diagonal
   entries +1/4 and -1/4 respectively. A balanced error-free readout with
   conditional success k/n needs G-(k/n)I positive semidefinite. The
   residual is the Gram matrix of the common abstention branch. We prove
   the quadratic tests for rational coordinates by clearing denominators.
   These statements do not construct the spin sectors, derive the coordinate
   description of the other sectors, or justify the trace rules. -/

theorem square (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : x ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hn hn

-- Four times the input Gram forms.
def g5 (x y : Int) := 4*(x*x + y*y) + x*y + y*x
def g6 (x y z : Int) :=
  4*(x*x + y*y + z*z) - x*y - y*x - y*z - z*y - z*x - x*z

def feasible5 (n k : Int) : Prop :=
  0 ≤ k ∧ ∀ x y : Int, 4*k*(x*x + y*y) ≤ n*g5 x y
def feasible6 (n k : Int) : Prop :=
  0 ≤ k ∧ ∀ x y z : Int, 4*k*(x*x + y*y + z*z) ≤ n*g6 x y z

theorem residual5 (x y : Int) :
    g5 x y - 3*(x*x + y*y) = (x+y)*(x+y) := by
  unfold g5
  simp only [Int.mul_add, Int.add_mul]
  omega

theorem residual6 (x y z : Int) :
    g6 x y z - 2*(x*x + y*y + z*z) =
      (x-y)*(x-y) + (y-z)*(y-z) + (z-x)*(z-x) := by
  unfold g6
  simp only [Int.mul_sub, Int.sub_mul]
  omega

theorem criterion5 (n k : Int) (hn : 0 < n) :
    feasible5 n k ↔ 0 ≤ k ∧ 4*k ≤ 3*n := by
  constructor
  · rintro ⟨hk, h⟩
    have ht := h 1 (-1)
    simp [g5] at ht
    exact ⟨hk, by omega⟩
  · rintro ⟨hk, h⟩
    refine ⟨hk, ?_⟩
    intro x y
    have l : 3*(x*x+y*y) ≤ g5 x y := by
      have := residual5 x y
      have := square (x+y)
      omega
    have a := Int.mul_le_mul_of_nonneg_right h
      (show 0 ≤ x*x + y*y by have := square x; have := square y; omega)
    rw [Int.mul_comm 3 n, Int.mul_assoc n] at a
    exact Int.le_trans a (Int.mul_le_mul_of_nonneg_left l (by omega))

theorem criterion6 (n k : Int) (hn : 0 < n) :
    feasible6 n k ↔ 0 ≤ k ∧ 2*k ≤ n := by
  constructor
  · rintro ⟨hk, h⟩
    have ht := h 1 1 1
    simp [g6] at ht
    exact ⟨hk, by omega⟩
  · rintro ⟨hk, h⟩
    refine ⟨hk, ?_⟩
    intro x y z
    have l : 2*(x*x+y*y+z*z) ≤ g6 x y z := by
      have := residual6 x y z
      have := square (x-y)
      have := square (y-z)
      have := square (z-x)
      omega
    have a := Int.mul_le_mul_of_nonneg_right (show 4*k ≤ 2*n by omega)
      (show 0 ≤ x*x + y*y + z*z by
        have := square x; have := square y; have := square z; omega)
    rw [Int.mul_comm 2 n, Int.mul_assoc n] at a
    exact Int.le_trans a (Int.mul_le_mul_of_nonneg_left l (by omega))

-- Total successes p/n on full-load admission, supplied useful masses.
theorem admitted5 (n k p : Int) (hn : 0 < n) (ok : feasible5 n k)
    (mass : 5*p = 2*k) : 10*p ≤ 3*n := by
  have := (criterion5 n k hn).mp ok
  omega

theorem admitted6 (n k p : Int) (hn : 0 < n) (ok : feasible6 n k)
    (mass : 20*p = 3*k) : 40*p ≤ 3*n := by
  have := (criterion6 n k hn).mp ok
  omega

theorem attained :
    (feasible5 20 15 ∧ 5*(6:Int) = 2*15 ∧ 10*(6:Int) = 3*20) ∧
    (feasible6 40 20 ∧ 20*(3:Int) = 3*20 ∧ 40*(3:Int) = 3*40) := by
  rw [criterion5 20 15 (by decide), criterion6 40 20 (by decide)]
  decide

-- One column of each scaled reciprocal basis. The other columns follow
-- by permutation. Diagonals of the inverse Gram matrices are 16/15 and 6/5.
theorem inverse5 (a b : Int) (row : 4*a + b = 4*15)
    (other : a + 4*b = 0) : a = 16 ∧ b = -4 := by omega

theorem inverse6 (a b c : Int) (row : 4*a - b - c = 4*5)
    (other : 4*b - a - c = 0) (last : 4*c - a - b = 0) :
    a = 6 ∧ b = 2 ∧ c = 2 := by omega

-- With a maximally mixed input of rank r and sector dimension m,
-- per-label probability f/n is m*(k/n)*(inverse diagonal)/r.
theorem mixed5 (n k f : Int) (h : 4*k = 3*n)
    (tr : 16*15*f = 4*16*k) : 5*f = n := by omega

theorem mixed6 (n k f : Int) (h : 2*k = n)
    (tr : 32*5*f = 3*6*k) : 160*f = 9*n ∧ 80*(2*f) = 9*n := by omega

-- For either intact or slip output, let a be its probability on the
-- corresponding true state, f its probability under maximally mixed
-- damage and b the normalized trace on the orthogonal complement.
-- All three use one scale. The normalized rank ratios are 10/16 and 20/32.
theorem no_safe_call (a b f : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (support : 8*f = 5*a + 3*b) (noFalse : f = 0) : a = 0 := by omega

-- Six-slot J=2, highest-weight coordinates. In the one-down subspace,
-- write x,y,z for the differences between each candidate's amplitude
-- and the triple's common amplitude. Vanishing total amplitude fixes the
-- latter to -(x+y+z)/6. Each support plane sets one difference to zero.
-- An additive conclusive amplitude vanishing on the second and third
-- planes vanishes everywhere, including the first plane. Labels may be
-- permuted. The coordinate premise and spin lowering are external.
theorem plane_exclusion (f : Int → Int → Int → Int)
    (add : ∀ a b c d e h, f (a+d) (b+e) (c+h) = f a b c + f d e h)
    (two : ∀ x z, f x 0 z = 0) (three : ∀ x y, f x y 0 = 0)
    (x y z : Int) : f x y z = 0 := by
  have eq := add x 0 z 0 y 0
  simpa [two, three] using eq

end Reach
