import Std
namespace LAW177
-- Diagonal subtractions disappear for an observable vanishing on both axes.
theorem axes (a b c d : Int) (h : b = 0) (k : c = 0) (j : d = 0) :
    a-b-c+d = a := by omega
-- Necessity of a large reading under a positive mixed insertion contrast.
theorem contrast (s yz y z r : Int)
    (h : 4*r < yz - y - z + s ∨ yz - y - z + s < -(4*r)) :
    s.natAbs > r.toNat ∨ yz.natAbs > r.toNat ∨ y.natAbs > r.toNat ∨ z.natAbs > r.toNat ∨ r < 0 := by
  omega
-- Two disjoint intervals and empty-count events.
def layer : Nat → Int
  | 0 => 1
  | 1 => -9
  | 2 => 16
  | 3 => -8
  | _ => 0
theorem empty (q : Int) : layer 0 * layer 0 * q = q := by simp [layer]
theorem tensor (m n : Nat) (h : m > 3 ∨ n > 3) : layer m * layer n = 0 := by
  have zero (t : Nat) (p : t > 3) : layer t = 0 := by
    obtain ⟨r,hr⟩ := Nat.exists_eq_add_of_le p
    rw [hr, Nat.add_comm]
    rfl
  rcases h with h|h
  · rw [zero m h,Int.zero_mul]
  · rw [zero n h,Int.mul_zero]
end LAW177
#print axioms LAW177.axes
#print axioms LAW177.contrast
#print axioms LAW177.empty
#print axioms LAW177.tensor
