import Std.Tactic
/-- Divergence of an arbitrary pair of oriented ladder circulations. -/
theorem ladder_circulations (m n : Int) :
  -((-m) + m) = 0 ∧
  (-m) - (-n) - (n-m) = 0 ∧
  (-n) - (-n) = 0 ∧
  m - m = 0 ∧
  m + (n-m) - n = 0 ∧
  (-n) + n = 0 := by omega
