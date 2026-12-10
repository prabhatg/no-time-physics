import Std

namespace Junction

/- Each integer step carries twice the physical output amplitude.
   The pair of coordinates is (p, q) where the bound amplitude is √3 q. -/
abbrev Pair := Int × Int

def X (v : Pair) : Pair := (v.1 - 3*v.2, v.1 + v.2)
def O (v : Pair) : Pair := (v.1 + 3*v.2, v.1 - v.2)

/- In the symmetric subspace multiply the four amplitudes by √3
   to get (p,p,p,3q). Sum minus twice each input is twice the star.
   Only the first and fourth outputs are needed by permutation symmetry. -/
def starEnds (p b : Int) : Pair :=
  (3*p + b - 2*p, 3*p + b - 2*b)

theorem restriction (p q : Int) :
    starEnds p (3*q) = ((O (p,q)).1, 3*(O (p,q)).2) ∧
    starEnds p (-3*q) = ((X (p,q)).1, 3*(X (p,q)).2) := by
  simp [starEnds, O, X]
  omega

theorem crossedThree (v : Pair) :
    X (X (X v)) = (-8*v.1, -8*v.2) := by
  simp [X]
  omega

theorem middleStraight (v : Pair) :
    X (O (X v)) = (4*(O v).1, 4*(O v).2) := by
  simp [X, O]
  omega

theorem crossedSix (v : Pair) :
    X (X (X (X (X (X v))))) = (64*v.1, 64*v.2) := by
  simp [X]
  omega

/- A shared direction (c/n,s/n) is a unit vector when n > 0 and h holds.
   u may itself be a numerator on another denominator. -/
theorem witness (u c s n : Int) (h : c*c + s*s = n*n) :
    (u*c)*c + (u*s)*s = u*(n*n) := by
  rw [← h, Int.mul_add, Int.mul_assoc, Int.mul_assoc]

theorem privateSign (u c s n : Int) (h : c*c + s*s = n*n) :
    (u*c)*(-c) + (u*s)*(-s) = (-u)*(n*n) := by
  simp only [Int.mul_neg, Int.neg_mul]
  have e := witness u c s n h
  omega

end Junction
