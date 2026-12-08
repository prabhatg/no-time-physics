import Std.Tactic

theorem boundaryCurrents (a b c z : Int) (balance : 6*z = 3*a + 2*b + c) :
    18*(a-z) = 6*(a-b)+3*(a-c) ∧
    12*(b-z) = 6*(b-a)+2*(b-c) ∧
    6*(c-z) = 3*(c-a)+2*(c-b) := by
  omega
