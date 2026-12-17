import Std
namespace Common
-- q in millionths, D in sixteenths. nu has W <=17/16, hence D <=68/16.
theorem staticMiss (q D : Nat) (hq : q ≤ 91702) (hl : D ≤ 68) :
    100 * (q*D) < 99 * (499698 * 65) := by
  have h := Nat.mul_le_mul hq hl
  omega
-- Saturation implies that every term of the nonnegative deficit vanishes.
theorem pinned (xs : List Nat) (hz : xs.sum = 0) : ∀ k ∈ xs, k = 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    rw [List.sum_cons] at hz
    intro k hk
    rcases List.mem_cons.mp hk with e | e
    · omega
    · exact ih (by omega) _ e
-- Kernel is constant on the exact floor support.
theorem constantKernel (w : List Nat) (k : Nat) :
    (w.map fun x => k*x*w.sum).sum = k*w.sum*w.sum := by
  suffices h : ∀ (v : List Nat) (s : Nat),
      (v.map fun x => k*x*s).sum = k*v.sum*s from h w w.sum
  intro v
  induction v with
  | nil => simp
  | cons x xs ih =>
    intro s
    simp only [List.map_cons,List.sum_cons,ih,Nat.mul_add,Nat.add_mul]
-- Rounded leading percentage implied by independent endpoints, 1e-12 ticks of ratio
theorem rounded (x : Nat) (lo : 10773847700 ≤ x) (hi : x ≤ 10773953660) :
    10773500000 < x ∧ x < 10774500000 := by omega
#print axioms staticMiss
#print axioms pinned
#print axioms constantKernel
#print axioms rounded
end Common
