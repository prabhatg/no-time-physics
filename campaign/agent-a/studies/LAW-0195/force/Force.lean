import Std
namespace Force195

-- If a nonnegative external current coefficient is a sum of nonnegative
-- insertion counts, its first moment is bounded by a cutoff plus the tail.
theorem insertion (weights : Nat → Nat) (counts : List Nat) (M : Nat) :
    (counts.map (fun n => n*weights n)).sum ≤
      M*(counts.map weights).sum +
      (counts.map (fun n => if n>M then n*weights n else 0)).sum := by
  induction counts with
  | nil => simp
  | cons n ns ih =>
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    by_cases h : n>M
    · rw [if_pos h]
      omega
    · rw [if_neg h]
      have hl := Nat.mul_le_mul_right (weights n) (show n≤M by omega)
      omega

-- Repeated temporal reflection over a tube block.
theorem doubling (w : Nat → Nat) (rp : ∀ t, (w t)^2 ≤ w (2*t)) (k : Nat) :
    (w 1)^(2^k) ≤ w (2^k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.pow_succ 2 k, Nat.pow_mul]
    have step := Nat.le_trans (Nat.pow_le_pow_left ih 2) (rp (2^k))
    rw [Nat.mul_comm 2 (2^k)] at step
    exact step

-- Concave sampled potentials starting at zero. Integer units suffice for
-- the telescoping identity and for all differences in any fixed rational grid.
theorem slope (u : Nat → Int) (origin : u 0=0)
    (concave : ∀ i, u (i+2)-u (i+1) ≤ u (i+1)-u i) (r : Nat) :
    (r:Int)*(u (r+1)-u r) ≤ u r := by
  induction r with
  | zero => simp [origin]
  | succ r ih =>
    have k := Int.mul_le_mul_of_nonneg_left (concave r) (Int.ofNat_nonneg r)
    rw [Int.ofNat_succ,Int.add_mul,Int.one_mul]
    generalize hh : u (r+1+1)=z
    have d : u (r+2)=z := hh
    have c := concave r
    rw [d] at k c
    omega

-- Matrix powers of the insertion. Every column is bounded by
-- its initial maximum times the row mass to the preceding power.
def combine {I : Type} (xs : List I) (p v : I → Nat) : Nat :=
  (xs.map (fun i => p i * v i)).sum

theorem column {I : Type} (xs : List I) (p v : I → Nat) (m : Nat)
    (bound : ∀ i, v i ≤ m) :
    combine xs p v ≤ (xs.map p).sum * m := by
  unfold combine
  induction xs with
  | nil => simp
  | cons i xs ih =>
    simp only [List.map_cons,List.sum_cons,Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left _ (bound i)) ih

theorem traceControl {I : Type} (xs : List I) (p : I → I → Nat)
    (v : Nat → I → Nat) (r m : Nat)
    (start : ∀ i, v 0 i ≤ m)
    (step : ∀ n i, v (n+1) i = combine xs (p i) (v n))
    (rows : ∀ i, (xs.map (p i)).sum ≤ r) (n : Nat) :
    ∀ i, v n i ≤ m*r^n := by
  induction n with
  | zero => simpa using start
  | succ n ih =>
    intro i
    rw [step,Nat.pow_succ,← Nat.mul_assoc,Nat.mul_comm (m*r^n)]
    exact Nat.le_trans (column xs (p i) (v n) _ ih)
      (Nat.mul_le_mul_right _ (rows i))

#print axioms insertion
#print axioms doubling
#print axioms slope
#print axioms traceControl
end Force195
