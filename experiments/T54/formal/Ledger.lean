import Std.Tactic

theorem exhausted_source (src stored escaped initial : Int)
    (h : src + stored + escaped = initial) : initial - src = stored + escaped := by omega
theorem two_contact_check : (16-9)*(16-9) = (49 : Nat) ∧ (16+9)*(16+9)=(625:Nat) := by decide
