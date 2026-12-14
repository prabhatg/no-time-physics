namespace Valuation

-- A nonzero S with ord S = d would have to cancel the H² term.
-- The two weak inequalities express vanishing of the coefficient
-- at the smaller order in the S equation when the remainders are higher.
theorem lower (m r d : Int)
  (first : m + d ≤ 2*r) (second : 2*r ≤ m + d)
  (small : r < m) :
  r + d < m + d ∧ r + d < m + r ∧ r + d < 2*m := by omega

-- One of the other H terms must reach the order of HS for cancellation.
theorem exclude (m r d : Int)
  (equal : m+d = 2*r)
  (cancel : m+d ≤ r+d ∨ m+r ≤ r+d ∨ 2*m ≤ r+d) :
  m ≤ r := by omega

-- The flat derivative is at least order m, and ord(f') >= 0.
-- A nonconstant series of order q in characteristic zero has derivative
-- of order q-1. This checks how far the scalar term moves in s.
theorem flat (m q : Nat) (pos : 0 < q) (bound : m ≤ q - 1) :
  8*m < 7*m + q := by omega

#print axioms lower
#print axioms exclude
#print axioms flat
end Valuation
