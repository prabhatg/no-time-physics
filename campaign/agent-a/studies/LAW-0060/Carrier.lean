import Lean

inductive Custody where
  | left | towardRight | right | towardLeft
  deriving DecidableEq

def next : Custody → Custody
  | .left => .towardRight
  | .towardRight => .right
  | .right => .towardLeft
  | .towardLeft => .left

def leftInventory : Custody → Nat
  | .left => 1
  | _ => 0

def rightInventory : Custody → Nat
  | .right => 1
  | _ => 0

def transitInventory : Custody → Nat
  | .towardRight | .towardLeft => 1
  | _ => 0

theorem conservationAtEveryState (s : Custody) :
    leftInventory s + rightInventory s + transitInventory s = 1 := by
  cases s <;> decide

theorem conservationAfterEveryLocalUpdate (s : Custody) :
    leftInventory (next s) + rightInventory (next s) + transitInventory (next s) = 1 :=
  conservationAtEveryState (next s)

theorem roundTripHasSameEndpointSnapshot (s : Custody) :
    next (next (next (next s))) = s := by
  cases s <;> decide

-- True directional count constrained by full endpoint logs.
theorem completeEndpointLedgerIdentifiesCount (a b send accept : Nat)
    (aSends : a = send) (bAccepts : b = accept)
    (matched : send = accept) : a = b :=
  aSends.trans (matched.trans bAccepts.symm)

theorem unevenCountsCannotBeACompleteJoin (moves send accept : Nat)
    (h : send ≠ accept) (hs : send = moves) (ha : accept = moves) : False :=
  h (hs.trans ha.symm)

def observed (history : List (Bool × Nat)) : List Nat :=
  history.filterMap (fun (seen, event) => if seen then some event else none)

theorem fullyHiddenLoopPreservesTranscript (prior : List (Bool × Nat))
    (outward inbound : Nat) :
    observed (prior ++ [(false, outward), (false, inbound)]) = observed prior := by
  simp [observed, List.filterMap_append]

theorem matchedObservationPreservesAnyDeterministicCall {Obs Result : Type}
    (estimate : Obs → Result) (a b : Obs) (h : a = b) : estimate a = estimate b :=
  congrArg estimate h

theorem exactCrossedClockFactorAndDisjointBands :
    (100 : Nat) * 104 = 104 * 100 ∧ 100 * 101 < 104 * 99 := by decide
