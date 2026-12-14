import Lean

structure Carrier where
  holder : Bool
  counter : Nat
  latch : Nat
  deriving DecidableEq

def bit (v : Bool) : Nat := if v then 1 else 0

def step (cap : Nat) (s : Carrier) (meter : Bool) (emit : Bool) : Option Carrier :=
  if (meter = true ∧ cap ≤ s.counter) ∨ (emit = true ∧ cap ≤ s.latch) then none
  else some ⟨!s.holder, s.counter + bit meter, s.latch + bit emit⟩

theorem localUpdate (cap : Nat) (s t : Carrier) (m e : Bool)
    (h : step cap s m e = some t) :
    t.holder = !s.holder ∧ t.counter = s.counter + bit m ∧ t.latch = s.latch + bit e := by
  unfold step at h
  split at h
  · simp at h
  · cases h
    exact ⟨rfl, rfl, rfl⟩

theorem normalHandoffAdvancesOnce (cap : Nat) (s t : Carrier) (e : Bool)
    (h : step cap s true e = some t) : t.counter = s.counter + 1 :=
  (localUpdate cap s t true e h).2.1

theorem emittedMarkAloneAdvancesLatch (cap : Nat) (s t : Carrier) (m : Bool)
    (h : step cap s m true = some t) : t.latch = s.latch + 1 :=
  (localUpdate cap s t m true h).2.2

theorem suppressedMarkPreservesLatch (cap : Nat) (s t : Carrier) (m : Bool)
    (h : step cap s m false = some t) : t.latch = s.latch :=
  (localUpdate cap s t m false h).2.2

theorem saturationRefusesNormalHandoff (cap : Nat) (s : Carrier) (e : Bool)
    (full : cap ≤ s.counter) : step cap s true e = none := by
  simp [step, full]

def run (cap : Nat) (s : Carrier) : List (Bool × Bool) → Option Carrier
  | [] => some s
  | (m, e) :: xs => (step cap s m e).bind (fun t => run cap t xs)

def meteredCount : List (Bool × Bool) → Nat
  | [] => 0
  | (m, _) :: xs => bit m + meteredCount xs

theorem historyCounterCountsMeteredHandoffs (cap : Nat) (xs : List (Bool × Bool))
    (start finish : Carrier) (h : run cap start xs = some finish) :
    finish.counter = start.counter + meteredCount xs := by
  induction xs generalizing start with
  | nil =>
    simp [run] at h
    subst finish
    simp [meteredCount]
  | cons action tail ih =>
    rcases action with ⟨m, e⟩
    cases hs : step cap start m e with
    | none => simp [run, hs] at h
    | some mid =>
      simp [run, hs] at h
      rw [ih mid h, (localUpdate cap start mid m e hs).2.1]
      simp [meteredCount, Nat.add_assoc]

theorem closedBypassLeavesCarrierRecordEqual (cap : Nat) (s : Carrier) :
    run cap s [(false, false), (false, false)] = some s := by
  cases s
  simp [run, step, bit]

-- The public model records one holder for this tag.
theorem oneTaggedCarrierInEndpointInventory (s : Carrier) :
    bit s.holder + bit (!s.holder) = 1 := by
  cases s.holder <;> decide

theorem equalPayloadGivesEqualCalls {Record Calls : Type}
    (forecast : Record → Calls) (a b : Record) (h : a = b) :
    forecast a = forecast b := congrArg forecast h
