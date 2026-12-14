import Lean

abbrev FourVector := Int × Int

def combine (a b : FourVector) : FourVector := (a.1 + b.1, a.2 + b.2)
def massSquared (a : FourVector) : Int := a.1 * a.1 - a.2 * a.2

theorem emitterConserves (p : Int) :
    combine (17, -p) (8, p) = (25, 0) := by
  simp [combine]
  omega

theorem absorberConserves (p : Int) :
    combine (17, -p) (8, p) = (25, 0) := emitterConserves p

theorem exactMassShells :
    massSquared (25, 0) = 625 ∧ massSquared (17, 8) = 225 ∧
    massSquared (17, -8) = 225 ∧ massSquared (8, 8) = 0 ∧
    massSquared (8, -8) = 0 := by decide

structure PairState (S : Type) where
  plus : S
  minus : S

def stepPlus {S : Type} (f : S → S) (q : PairState S) : PairState S :=
  {q with plus := f q.plus}

def stepMinus {S : Type} (g : S → S) (q : PairState S) : PairState S :=
  {q with minus := g q.minus}

theorem independentTaggedUpdatesCommute {S : Type} (f g : S → S) (q : PairState S) :
    stepPlus f (stepMinus g q) = stepMinus g (stepPlus f q) := rfl

def absorb (emitted alreadyAbsorbed : Bool) : Option Bool :=
  if emitted && !alreadyAbsorbed then some true else none

theorem absorptionRequiresEmission (prior : Bool) : absorb false prior = none := rfl

theorem absorbedCarrierCannotBeReused (emitted : Bool) : absorb emitted true = none := by
  cases emitted <;> decide

theorem oddStageClosesTheNextSquare (n : Nat) :
    (n + 1) * (n + 1) = n * n + (2 * n + 1) := by
  simp [Nat.add_mul, Nat.mul_add]
  omega

theorem exactBenchmarkAndBypassArithmetic :
    (90 : Nat) * 10 = 30 * 30 ∧ 50 * 50 = 2500 ∧ 30 * 5 = 50 * 3 ∧
    52 * 52 = 2500 + 204 ∧ 50 * 26 = 52 * 25 ∧ 50 * 101 < 52 * 99 := by decide

theorem equalRecordsForceEqualCalls {Record Calls : Type} (f : Record → Calls)
    (x y : Record) (h : x = y) : f x = f y := congrArg f h
