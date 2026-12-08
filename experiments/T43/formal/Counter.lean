import Std.Tactic

theorem modularUnwrite (n s : Int) : ((n+s)-s)%32=n%32 := by simp
