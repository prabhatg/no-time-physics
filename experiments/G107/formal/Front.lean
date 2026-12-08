import Std.Tactic

theorem localStep (position stage : Nat) (h : position ≤ stage) :
    position + 1 ≤ stage + 1 := by omega

theorem unreachable (position stage length : Nat) (h : position ≤ stage) (prior : stage < length) :
    position ≠ length := by omega
