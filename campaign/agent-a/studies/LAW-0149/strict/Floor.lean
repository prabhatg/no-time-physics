import Std
namespace Directed
-- Every vector in a polynomial source subspace is closed.
-- At most rank d0 of them can disappear into boundaries.
theorem floor (closed dim incoming outgoing lost pairs : Nat)
    (complex : outgoing + incoming ≤ dim)
    (bounds : lost ≤ outgoing)
    (index : closed ≤ pairs + 3 + lost) :
    closed + incoming ≤ pairs + 3 + dim := by omega

theorem sectors (l q r : Nat)
    (h : 14 + 1 ≤ l + 3 + 8 ∧ 11 ≤ q + 3 + 5 ∧ 11 ≤ r + 3 + 5) :
    4 ≤ l ∧ 3 ≤ q ∧ 3 ≤ r ∧ 10 ≤ l + q + r := by omega

theorem sharp (l q r : Nat)
    (h : l ≥ 4 ∧ q ≥ 3 ∧ r ≥ 3)
    (rank : l+2 ≤ 6 ∧ q+1 ≤ 4 ∧ r+1 ≤ 4) :
    l=4 ∧ q=3 ∧ r=3 ∧ 3*(q+r)=18 ∧ 3*(l+q)=21 ∧ 3*(l+r)=21 := by omega

#print axioms floor
#print axioms sectors
#print axioms sharp
end Directed
