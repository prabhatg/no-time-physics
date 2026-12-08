import Std.Tactic

def outcome (b : Bool) : Int := if b then 1 else -1

theorem deterministicLocalBound (a a' b b' : Bool) :
    let s := outcome a*(outcome b+outcome b') + outcome a'*(outcome b-outcome b')
    s=2 ∨ s=(-2) := by
  cases a <;> cases a' <;> cases b <;> cases b' <;> decide
