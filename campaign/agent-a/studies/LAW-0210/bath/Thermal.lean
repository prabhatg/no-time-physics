import Std
namespace Thermal
-- Any positive common shape moment clears from a cross-product test.
theorem ratio (near far shape lo hi : Nat) (nz : 0 < shape)
    (l : lo*shape ≤ far) (h : near ≤ hi*shape)
    (sep : 11*hi < 5*lo) : 11*near < 5*far := by
  have p := Nat.mul_lt_mul_of_pos_right sep nz
  rw [Nat.mul_assoc, Nat.mul_assoc] at p
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left 11 h)
    (Nat.lt_of_lt_of_le p (Nat.mul_le_mul_left 5 l))

-- Union failure probability in cleared units.
theorem aggregate (p : List Nat) (limit : Nat)
    (h : ∀ x ∈ p, x ≤ limit) : p.sum ≤ p.length*limit := by
  induction p with
  | nil => simp
  | cons x xs ih =>
    have k := ih (fun a ha => h a (by simp [ha]))
    have e := h x (by simp)
    simp only [List.sum_cons,List.length_cons,Nat.add_mul,Nat.one_mul]
    omega

-- Corrected gap from the redshift link on common rational units.
theorem reference (r f R m : Nat) (h : r*f=R) : r*(f*m)=R*m := by
  rw [← Nat.mul_assoc, h]
#print axioms ratio
#print axioms reference
#print axioms aggregate
end Thermal
