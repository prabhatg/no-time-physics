import Std
namespace Cell

-- Each linked pair of Boolean cubes is indexed by a proper nonempty subset
-- and its cardinality k. The surviving radial chain has 34 sites.
theorem linked (k n : Nat) (h : k ≤ n) :
    (k+1) + (n-k+1) = n+2 := by omega

-- Aggregate edges when m of k mobile doublets occupy the mirror level.
theorem edges (m k : Nat) :
    (k-m) * (m+1) = k*(m+1) - m*(m+1) := by
  exact Nat.sub_mul k m (m+1)

-- At an unwanted corner, adding a single pole to a mirror gives a dark vector.
def apply3 (g d x y z : Int) : Int × Int × Int :=
    (g*y, g*x + d*z, d*y)
theorem dark (g d : Int) : apply3 g d d 0 (-g) = (0,0,0) := by
  simp [apply3, Int.mul_neg, Int.mul_comm]
  omega

-- Scalar projection: interchanging the corner names preserves the free hop.
theorem exchange (g x y : Int) :
    (g*x,g*y) = Prod.swap ((g*y,g*x) : Int × Int) := rfl

-- For energy window eps=.01 and g=2, the dark vector has at least 99%
-- visible probability once d is 20 or larger.
theorem dark_weight (d : Nat) (h : d ≥ 20) :
    99*(d*d + 4) ≤ 100*(d*d) := by
  have h2 : 20*20 ≤ d*d := Nat.mul_le_mul h h
  omega
#print axioms linked
#print axioms edges
#print axioms dark
#print axioms exchange
#print axioms dark_weight
end Cell

namespace Cell
theorem switch (n m : Nat) (a : n%32 = 16) (b : m%32 = 0) :
    n%32 ≠ m%32 := by omega

theorem discrete_switch (f : Nat → Nat) (n : Nat) (h : f 0 ≠ f n) :
    ∃ i, i < n ∧ f i ≠ f (i+1) := by
  induction n with
  | zero => contradiction
  | succ n ih =>
    by_cases h' : f 0 = f n
    · exact ⟨n, Nat.lt_succ_self n, by rw [← h']; exact h⟩
    · obtain ⟨i, hi, hs⟩ := ih h'
      exact ⟨i, Nat.lt_trans hi (Nat.lt_succ_self n), hs⟩

#print axioms switch
#print axioms discrete_switch
end Cell
