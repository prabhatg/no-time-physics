import Lean

abbrev CInt := Int × Int

def cmul (a b : CInt) : CInt :=
  (a.1 * b.1 - a.2 * b.2, a.1 * b.2 + a.2 * b.1)

def conj (a : CInt) : CInt := (a.1, -a.2)

-- Normalization of the three rays multiplies the Bargmann product by
-- a positive real factor, so only its unnormalized Gaussian integer matters.
theorem positiveLoopOverlapProduct :
    cmul (cmul (1, 0) (1, 1)) (1, 0) = (1, 1) := by decide

theorem reversedLoopConjugates :
    cmul (cmul (1, 0) (1, -1)) (1, 0) = conj (1, 1) := by decide

theorem exactRamseyMatch (count : Int) :
    (count + 16) % 128 = (count + 16 + 0) % 128 ∧
    (count + 0) % 128 = (count + 16 - 16) % 128 := by
  simp

-- Check orthogonal columns and the common squared norm before division.
theorem sinkRotationNumerators :
    (2499 : Int)^2 + 100^2 = 2501^2 ∧
    (2499 : Int) * (-100) + 100 * 2499 = 0 ∧
    (399 : Int)^2 + 40^2 = 401^2 ∧
    (399 : Int) * (-40) + 40 * 399 = 0 := by decide

def aliveWeight : List Nat → Nat
  | [] => 1
  | a :: rest => a * a * aliveWeight rest

theorem survivalFactorsCompose (prior tail : List Nat) :
    aliveWeight (prior ++ tail) = aliveWeight prior * aliveWeight tail := by
  induction prior with
  | nil => simp [aliveWeight]
  | cons a rest ih => simp [aliveWeight, ih, Nat.mul_assoc]

structure Bank where
  empty : Nat
  aliveNumerator : Nat
  aliveDenominator : Nat
  deriving DecidableEq

def useCell (s : Bank) (a den : Nat) : Option Bank :=
  match s.empty with
  | 0 => none
  | count + 1 => some ⟨count, s.aliveNumerator * a, s.aliveDenominator * den⟩

theorem emptyBankRefuses (a den x y : Nat) :
    useCell ⟨0, x, y⟩ a den = none := rfl

theorem acceptedContactConsumesOneCell (count a den x y : Nat) :
    useCell ⟨count+1, x, y⟩ a den = some ⟨count, x*a, y*den⟩ := rfl

theorem identicalRecordForcesIdenticalForecast {Record Forecast : Type}
    (model : Record → Forecast) (a b : Record) (same : a = b) :
    model a = model b := congrArg model same
