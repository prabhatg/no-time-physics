import Lean

structure CellState where
  fresh : Bool
  closes : Nat
  aliveNumerator : Nat
  deriving DecidableEq

def bit (b : Bool) : Nat := if b then 1 else 0

def touch (s : CellState) (audited : Bool) (a : Nat) : Option CellState :=
  if s.fresh then some ⟨false, s.closes + bit audited, s.aliveNumerator * a⟩
  else none

theorem rationalRotations :
    (1599 : Int)^2 + 80^2 = 1601^2 ∧
    (1599 : Int) * (-80) + 80 * 1599 = 0 ∧
    (224 : Int)^2 + 30^2 = 226^2 ∧
    (224 : Int) * (-30) + 30 * 224 = 0 := by decide

theorem witnessedContactClosesWithoutReadingTarget (n x a : Nat) :
    touch ⟨true, n, x⟩ true a = some ⟨false, n + 1, x * a⟩ := rfl

theorem auxiliaryContactLeavesPublicCounter (n x a : Nat) :
    touch ⟨true, n, x⟩ false a = some ⟨false, n, x * a⟩ := by
  simp [touch, bit]

theorem closedCellRefuses (n x a : Nat) (audited : Bool) :
    touch ⟨false, n, x⟩ audited a = none := rfl

theorem additionalMeteredOpportunityChangesCounter (n : Nat) :
    n + 16 ≠ n := by omega

theorem equalTotalDoesNotFixTypedContactVector (n m : Nat) :
    (n + 12) + m = n + (m + 12) ∧ (n + 12, m) ≠ (n, m + 12) := by
  constructor
  · omega
  · intro eq
    have h := congrArg Prod.fst eq
    simp at h

theorem identicalWitnessForcesIdenticalCall {Record Call : Type}
    (reader : Record → Call) (a b : Record) (same : a = b) : reader a = reader b :=
  congrArg reader same
