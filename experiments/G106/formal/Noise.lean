import Std.Tactic

theorem branchTime (hop flights turns : Nat) :
    (flights * hop + flights * hop) + turns * hop = (2 * flights + turns) * hop := by
  simp [Nat.add_mul, Nat.mul_assoc, Nat.two_mul]
