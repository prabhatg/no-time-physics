import Std.Tactic

-- A and a^-1 with numerators (1,+1) and (1,-1); each matrix has denominator sqrt(2).
theorem sameDoublet : (1*1-1*(-1) : Int)=2 ∧ (1*(-1)+1*1 : Int)=0 := by decide
-- Four direct A factors have normalized scalar amplitude -1.
theorem center : ((0*0-2*2 : Int) = -4) := by decide
