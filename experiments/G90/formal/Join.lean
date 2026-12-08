import Std

namespace G90

def precedes (p q : Nat × Nat) : Prop := p.1 ≤ q.1 ∧ p.2 ≤ q.2 ∧ p ≠ q

-- Every linear extension sees an at-home diagonal event on the same side of
-- reunion. A hit at the same event counts by the specified inclusive rule.
theorem diagonal_rank (rank : Nat × Nat → Nat)
    (ordered : ∀ a b, precedes a b → rank a < rank b) (k n : Nat) :
    rank (k,k) ≤ rank (n,n) ↔ k ≤ n := by
  constructor
  · intro h
    by_cases ok : k ≤ n
    · exact ok
    · have lt : n < k := by omega
      have p : precedes (n,n) (k,k) := by
        refine ⟨Nat.le_of_lt lt,Nat.le_of_lt lt,?_⟩
        intro eq
        have same : n = k := congrArg Prod.fst eq
        omega
      have contra := ordered (n,n) (k,k) p
      omega
  · intro h
    by_cases eq : k = n
    · simp [eq]
    · have p : precedes (k,k) (n,n) := by
        refine ⟨h,h,?_⟩
        intro pairEq
        exact eq (congrArg Prod.fst pairEq)
      exact Nat.le_of_lt (ordered (k,k) (n,n) p)

-- Once front labels are scaled to natural numbers, the k-th echo arrived
-- precisely when k*period does not exceed the reunion label.
theorem echoes (rank : Nat × Nat → Nat)
    (ordered : ∀ a b, precedes a b → rank a < rank b) (period k n : Nat) :
    rank (k*period,k*period) ≤ rank (n,n) ↔ k*period ≤ n :=
  diagonal_rank rank ordered (k*period) n

end G90
