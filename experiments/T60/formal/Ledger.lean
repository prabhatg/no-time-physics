import Std.Tactic
theorem scaled_chain (a b : Nat) : (a*b)*(a*b)=(a*a)*(b*b) := by simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
