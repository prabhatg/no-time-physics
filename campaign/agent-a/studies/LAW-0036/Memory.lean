import Std
namespace Memory
variable {S : Type} (T : S → S)

def step : Nat → S → S
  | 0 => id
  | n+1 => fun s => step n (T s)

theorem combine (a b : Nat) (s : S) :
    step T b (step T a s) = step T (a+b) s := by
  induction a generalizing s with
  | zero => simp [step]
  | succ n ih =>
    rw [Nat.succ_add]
    exact ih (T s)

variable (U : Nat → S → S)
def deliver : List Nat → S → S
  | [], s => s
  | n::ns, s => deliver ns (U n s)

variable (limit : Nat)
    (vac : ∀ s, U 0 s = s)
    (link : ∀ n, n+1 ≤ limit → ∀ s, U (n+1) s = U n (U 1 s))

include vac link in
theorem powers (n : Nat) (bound : n ≤ limit) (s : S) :
    U n s = step (U 1) n s := by
  induction n generalizing s with
  | zero => exact vac s
  | succ n ih =>
    rw [link n bound s]
    exact ih (by omega) (U 1 s)

include vac link in
theorem grouping (ns : List Nat) (bound : ns.sum ≤ limit) (s : S) :
    deliver U ns s = U ns.sum s := by
  induction ns generalizing s with
  | nil => exact (vac s).symm
  | cons n ns ih =>
    rw [List.sum_cons] at bound
    rw [deliver, List.sum_cons, ih (by omega), powers U limit vac link ns.sum (by omega),
        powers U limit vac link n (by omega), combine, powers U limit vac link _ bound]

-- Reset-only equality for all ordered pairs also suffices from that reset.
theorem resetPairs (r : S)
    (pairs : ∀ a b, a+b ≤ limit → U b (U a r) = U (a+b) r)
    (ns : List Nat) (a : Nat) (bound : a+ns.sum ≤ limit) :
    deliver U ns (U a r) = U (a+ns.sum) r := by
  induction ns generalizing a with
  | nil => simp [deliver]
  | cons n ns ih =>
    rw [List.sum_cons] at bound
    rw [deliver, List.sum_cons, pairs a n (by omega), ← Nat.add_assoc]
    exact ih _ (by omega)

theorem fromReset (r : S) (zero : U 0 r = r)
    (pairs : ∀ a b, a+b ≤ limit → U b (U a r) = U (a+b) r)
    (ns : List Nat) (bound : ns.sum ≤ limit) :
    deliver U ns r = U ns.sum r := by
  simpa [zero] using resetPairs U limit r pairs ns 0 (by simpa)
end Memory
