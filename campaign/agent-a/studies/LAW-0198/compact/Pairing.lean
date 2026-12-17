import Std
namespace Disk198

-- Prefix has A letters in the eventual exit direction and t transverse.
-- There is a dummy if needed. At j < ceil(t/4), a transverse
-- letter remains. At least 1/4 of its possible partners are axial.
theorem exposure (A t dummy j a b : Nat)
    (size : t ≤ 2*A) (odd : dummy ≤ 1) (early : 4*j < t)
    (axial : A ≤ a+j) (side : t ≤ b+2*j) :
    0 < b ∧ A+t+dummy-(2*j+1) ≤ 4*a ∧ 0 < a := by
  omega

-- A successful draw costs a factor 19983/20000. Pass to the
-- common integer denominator 80000.
theorem average (a n : Nat) (quarter : n ≤ 4*a) (part : a ≤ n) :
    79932*a + 80000*(n-a) ≤ 79983*n := by omega

theorem multiply (u : Nat → Nat) (j : Nat)
    (contract : ∀ k, k < j → 80000 * u (k+1) ≤ 79983 * u k) :
    80000^j * u j ≤ 79983^j * u 0 := by
  induction j with
  | zero => simp
  | succ n ih =>
    have h := ih (fun k hk => contract k (by omega))
    have v := Nat.mul_le_mul_left (80000^n) (contract n (by omega))
    have w := Nat.mul_le_mul_left 79983 h
    rw [Nat.pow_succ, Nat.pow_succ, Nat.mul_assoc, Nat.mul_comm (79983^n),
        Nat.mul_assoc]
    rw [← Nat.mul_assoc (80000^n) 79983, Nat.mul_comm (80000^n) 79983,
        Nat.mul_assoc 79983] at v
    exact Nat.le_trans v w

-- Distinct adjacent pairs lie between disjoint diagonal layers of
-- fine edges. Labels below are the sum of the coordinates at the tail.
theorem blocks (j k u v : Nat) (order : j < k)
    (left : u < 4*j+4) (right : 4*k ≤ v) : u ≠ v := by omega

theorem classSize (R t : Nat) :
    R*(R+1)*(R+2) ≤ (R+t)*(R+t+1)*(R+t+2) := by
  exact Nat.mul_le_mul (Nat.mul_le_mul (by omega) (by omega)) (by omega)

#print axioms exposure
#print axioms average
#print axioms multiply
#print axioms blocks
#print axioms classSize
end Disk198
