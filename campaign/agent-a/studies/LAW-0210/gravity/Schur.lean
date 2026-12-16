import Std
namespace Schur
-- Finite comparison of an interaction against its positive row estimate.
theorem comparison (a b : Nat) : 2*a*b ≤ a*a + b*b := by
  have h (x y : Nat) (hx : x ≤ y) : x*y + y*x ≤ x*x + y*y := by
    have m := Nat.mul_le_mul_right (y-x) hx
    rw [Nat.mul_sub, Nat.mul_sub] at m
    have j := Nat.mul_le_mul_left x hx
    have k := Nat.mul_le_mul_left y hx
    omega
  rw [Nat.mul_assoc, Nat.two_mul]
  rcases Nat.le_total a b with e | e
  · have g := h a b e
    rw [Nat.mul_comm b a] at g
    omega
  · have g := h b a e
    rw [Nat.mul_comm b a] at g
    omega
theorem pairedSum (xs : List (Nat × Nat)) :
    (xs.map (fun x => 2*x.1*x.2)).sum ≤ (xs.map (fun x => x.1*x.1+x.2*x.2)).sum := by
  induction xs with
  | nil => simp
  | cons y ys ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Nat.add_le_add (comparison _ _) ih
#print axioms comparison
#print axioms pairedSum
end Schur
