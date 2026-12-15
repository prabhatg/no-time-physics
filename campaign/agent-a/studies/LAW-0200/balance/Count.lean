import Std
namespace Count

-- Orientation of one massless Weyl block at the eight zeros.
def sign (x : Bool) : Int := if x then -1 else 1
def index (x y z : Bool) : Int := sign x * sign y * sign z

theorem cancel (x y z : Bool) : index x y z + index (!x) y z = 0 := by
  cases x <;> cases y <;> cases z <;> decide

theorem net :
    index false false false + index false false true +
    index false true false + index false true true +
    index true false false + index true false true +
    index true true false + index true true true = 0 := by decide

-- In a staggered cell Gamma1 Gamma2 Gamma3 sends each basis vector
-- to the opposite corner, up to phase.
def opposite (p : Bool × Bool × Bool) := (!p.1, !p.2.1, !p.2.2)

theorem no_diagonal (p : Bool × Bool × Bool) : opposite p ≠ p := by
  rcases p with ⟨x,y,z⟩
  cases x <;> cases y <;> cases z <;> decide

theorem taste_count (left right : Nat)
    (size : 2*left+2*right=8) (trace : 2*left=2*right) :
    left=2 ∧ right=2 := by omega

-- Positive staggered count, counting one complex oscillator as one boson.
theorem balance (b s : Nat) (energy : 2*b=s) (nonempty : 0 < b+s) :
    1 ≤ b ∧ 2 ≤ s := by omega

-- In units of an arbitrary common denominator, I and J are the two
-- nonzero mixed velocity moments after integrating by parts.
theorem defect (b s I J : Nat) (nonempty : 0 < b+s)
    (strict : 2*J < I) :
    0 < 4*b*(I-2*J)+s*(I+J) := by
  by_cases h : 0 < b
  · have t := Nat.mul_pos (show 0 < 4*b by omega) (show 0 < I-2*J by omega)
    omega
  · have t := Nat.mul_pos (show 0 < s by omega) (show 0 < I+J by omega)
    omega

theorem counted_identity (I J : Int) :
    4*(I-2*J)+2*(I+J) = 6*(I-J) := by omega

theorem conformal (I J : Int) (strict : 2*J < I) :
    3*I < 6*(I-J) := by omega

#print axioms cancel
#print axioms net
#print axioms no_diagonal
#print axioms taste_count
#print axioms balance
#print axioms defect
#print axioms counted_identity
#print axioms conformal
end Count
