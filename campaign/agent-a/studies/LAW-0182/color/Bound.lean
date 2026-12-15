import Std
/- Segment counts x, d, z and nonnegative integer energy units.
   The proof isolates the width allocation used also for real energies. -/
theorem allocate (x d z : Nat) :
    ∃ p q : Nat, p ≤ x ∧ q ≤ z ∧ p+q ≤ d ∧ p+q = min d (x+z) := by
  refine ⟨min x (min d (x+z)), min d (x+z) - min x (min d (x+z)), ?_⟩
  omega

theorem lower (x d z A B C E : Nat)
    (left : E ≤ A+B) (right : E ≤ B+C) :
    min d (x+z)*E ≤ x*A + d*B + z*C := by
  obtain ⟨p,q,hx,hz,hd,hm⟩ := allocate x d z
  have h1 := Nat.mul_le_mul_left p left
  have h2 := Nat.mul_le_mul_left q right
  have h3 := Nat.mul_le_mul_right A hx
  have h4 := Nat.mul_le_mul_right C hz
  have h5 := Nat.mul_le_mul_right B hd
  rw [← hm, Nat.add_mul]
  rw [Nat.mul_add] at h1 h2
  rw [Nat.add_mul] at h5
  omega

theorem attain (x d z E : Nat) :
    ∃ A B C : Nat, E ≤ A + B ∧ E ≤ B + C ∧
    x*A + d*B + z*C = min d (x+z)*E := by
  by_cases h : d ≤ x + z
  · exact ⟨0,E,0,by simp [show min d (x+z) = d by omega]⟩
  · exact ⟨E,0,E,by simp [show min d (x+z) = x+z by omega, Nat.add_mul]⟩

#print axioms allocate
#print axioms lower
#print axioms attain
