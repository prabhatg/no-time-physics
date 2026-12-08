import Std.Tactic

-- Cleared denominators for (1 + (4/5)^2)/2 = 41/50 and (1 - (4/5)^4)/2 = 369/1250.
theorem matchedBin : 50*(5^2+4^2) = 41*(2*5^2) ∧ 1250*(5^4-4^4) = 369*(2*5^4) := by decide
