import Std
namespace Counter

-- One provisioned energy quantum per live record. Collisions within
-- a bin cannot spend another quantum until reset.
def count : Nat → List Nat → Nat
  | _, [] => 0
  | 0, _::_ => 0
  | n+1, x::xs => if x = 0 then count (n+1) xs else count n xs + 1

theorem bound (L : List Nat) (n : Nat) :
    count n L = min n (L.filter (fun i => i != 0)).length := by
  induction L generalizing n with
  | nil => simp [count]
  | cons x xs ih =>
    cases n with
    | zero => simp [count]
    | succ n =>
      by_cases g : x = 0
      · simp [g,count,ih]
      · simp [g,count,ih]

theorem balance (L : List Nat) (n : Nat) : n - count n L + count n L = n := by
  rw [bound]
  omega

theorem passive (L : List Nat) : count 0 L = 0 := by simp [bound]
theorem saturation (L M : List Nat) (n : Nat)
  (a : n ≤ (L.filter (fun i => i != 0)).length)
  (b : n ≤ (M.filter (fun i => i != 0)).length) :
  count n L = count n M := by
  rw [bound,bound]
  omega

theorem distinguish (n k j t : Nat) (h : t ≤ n) :
    (min n k < t ∧ t ≤ min n j) ↔ k < t ∧ t ≤ j := by omega

#print axioms bound
#print axioms balance
#print axioms passive
#print axioms saturation
#print axioms distinguish
end Counter
