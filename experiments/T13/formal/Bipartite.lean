import Lean

namespace T13

universe u

/-- False is S and true is either A or B. The spatial and internal bits add mod 2. -/
def joint (position internal : Bool) : Bool := Bool.xor position internal

theorem hop_flips (position internal : Bool) :
    joint (!position) internal = !(joint position internal) := by
  cases position <;> cases internal <;> rfl

theorem exchange_flips (position internal : Bool) :
    joint position (!internal) = !(joint position internal) := by
  cases position <;> cases internal <;> rfl

inductive Walk {V : Type u} (edge : V → V → Prop) : Nat → V → V → Prop
  | nil (v : V) : Walk edge 0 v v
  | snoc {n : Nat} {s v w : V} : Walk edge n s v → edge v w → Walk edge (n+1) s w

def flipN (start : Bool) : Nat → Bool
  | 0 => start
  | n+1 => !(flipN start n)

/-- Each nonzero term in a Hamiltonian matrix power is carried by a walk.
    Only the combinatorial parity statement is encoded here. -/
theorem walk_color {V : Type u} {edge : V → V → Prop} (color : V → Bool)
    (hflip : ∀ {v w}, edge v w → color w = !(color v))
    {n : Nat} {s v : V} (path : Walk edge n s v) :
    color v = flipN (color s) n := by
  induction path with
  | nil => rfl
  | snoc p h ih => exact (hflip h).trans (congrArg Bool.not ih)

theorem flipN_twice (s : Bool) (n : Nat) : flipN s (n+2) = flipN s n := by
  change Bool.not (Bool.not (flipN s n)) = flipN s n
  cases flipN s n <;> rfl

end T13

#print axioms T13.hop_flips
#print axioms T13.exchange_flips
#print axioms T13.walk_color
#print axioms T13.flipN_twice
