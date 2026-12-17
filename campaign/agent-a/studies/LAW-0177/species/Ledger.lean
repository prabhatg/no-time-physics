import Std
namespace Ledger
-- 18 b added by f Weyl and s complex fundamental triplets.
theorem colorBudget (f s n : Nat) (budget : 3*f + 6*s ≤ n) :
    6*f + 3*s ≤ 2*n := by omega

theorem colorSign (n : Nat) : 33 < 2*n ↔ 17 ≤ n := by omega
theorem weakSign (n : Nat) : 43 < 8*n ↔ 6 ≤ n := by omega

-- Third powers of the two left-handed charges of a Dirac pair
theorem pair (y : Int) : y + (-y) = 0 ∧ y^3 + (-y)^3 = 0 := by
  simp [Int.pow_succ,Int.neg_mul,Int.mul_neg]
  omega

-- Scaled coefficients 120 c and 720 a for scalar to Weyl exchange
theorem exchange (s f v n : Nat) :
    s+3*(f+n)+12*v = (s+n)+3*f+12*v+2*n ∧
    2*s+11*(f+n)+124*v = 2*(s+n)+11*f+124*v+9*n := by omega

theorem lattice (m : Int) (lo : 98 ≤ 41+2*m) (hi : 41+2*m ≤ 99) : m=29 := by omega

#print axioms colorBudget
#print axioms colorSign
#print axioms weakSign
#print axioms pair
#print axioms exchange
#print axioms lattice
end Ledger
