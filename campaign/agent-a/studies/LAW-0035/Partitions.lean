import Std

-- d may represent any increment label, including a unit complex phase.
-- Exchange links identify increments reflected about two adjacent centres.
theorem adjacentTotals {α : Type} (d : Nat → α) (n : Nat)
    (larger : ∀ i, 1 ≤ i → i ≤ n → d i = d (n + 1 - i))
    (smaller : ∀ i, 1 ≤ i → i < n → d i = d (n - i))
    (j : Nat) (pos : 1 ≤ j) (bound : j ≤ n) : d j = d 1 := by
  induction j with
  | zero => omega
  | succ j ih =>
    by_cases start : j = 0
    · subst j
      rfl
    · have a := larger (j + 1) (by omega) bound
      have b := smaller j (by omega) (by omega)
      rw [show n + 1 - (j + 1) = n - j by omega] at a
      exact a.trans (b.symm.trans (ih (by omega) (by omega)))

-- Exact unwrapped integer lift, with the calibration and a constant increment.
theorem linearLift (f : Nat → Int) (unit : Int) (n : Nat) (vacuum : f 0 = 0)
    (step : ∀ j, j < n → f (j + 1) - f j = unit)
    (j : Nat) (bound : j ≤ n) : f j = j * unit := by
  induction j with
  | zero => simp [vacuum]
  | succ j ih =>
    have h := step j (by omega)
    rw [ih (by omega)] at h
    rw [show ((j+1 : Nat) : Int) = (j : Int) + 1 by omega, Int.add_mul, Int.one_mul]
    omega

-- An exact lift that is linear on every used packet is independent of grouping.
theorem regroup (unit : Int) (xs : List Nat) :
    (xs.map (fun k : Nat => (k : Int) * unit)).sum = (xs.sum : Int) * unit := by
  induction xs with
  | nil => simp
  | cons k xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    rw [show ((k + xs.sum : Nat) : Int) = (k : Int) + (xs.sum : Int) by omega, Int.add_mul]
