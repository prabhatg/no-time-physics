import Std.Tactic
-- Uniform probability on the 32-site relative ring. Each non-antipodal positive
-- distance occurs twice. The last term is the unique antipode.
theorem uniformMeanNumerator :
    2*(1+2+3+4+5+6+7+8+9+10+11+12+13+14+15:Nat) + 16 = 32*8 := by decide
