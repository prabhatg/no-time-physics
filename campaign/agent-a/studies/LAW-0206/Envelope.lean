import Std
namespace Width
-- Floor of one weighted sum, fractions multiplied by common denominators.
theorem lower (d w b : Int) (hd : d ≥ 6435) (hw : w ≤ 1700)
    (h : 11*b ≥ 4*d-5*w) : 11*b ≥ 17240 := by omega

def norm (s : List Nat) := s.sum
def one (x : Nat) (s : List Nat) := (s.map (fun y => x*y)).sum
def two (s : List Nat) := (s.map (fun x => one x s)).sum
theorem row (x : Nat) (s : List Nat) : one x s = x * norm s := by
  unfold one norm
  induction s with
  | nil => simp
  | cons a s ih => simp [Nat.mul_add, ih]
theorem orderedPairs (s : List Nat) : two s = norm s * norm s := by
  unfold two
  simp only [row]
  suffices h : ∀ l : List Nat, (l.map (fun x => x * norm s)).sum = l.sum * norm s from h s
  intro l
  induction l with
  | nil => simp
  | cons a l ih => simp [ih,Nat.add_mul]
theorem floor (u v c : Nat) (h : v ≤ u) :
    c*(v*v) ≤ c*(u*u) := Nat.mul_le_mul_left c (Nat.mul_le_mul h h)
#print axioms lower
#print axioms orderedPairs
#print axioms floor
end Width
