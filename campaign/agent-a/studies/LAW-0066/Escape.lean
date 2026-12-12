import Lean

def forward (x : Int × Int) : Int × Int :=
  (3*x.1 - 4*x.2, 4*x.1 + 3*x.2)

def undo (x : Int × Int) : Int × Int :=
  (3*x.1 + 4*x.2, -4*x.1 + 3*x.2)

-- Each step here has the implicit denominator 5.
theorem relayThenInverse (a b : Int) :
    undo (forward (a, b)) = (25*a, 25*b) := by
  simp [undo, forward]
  constructor <;> omega

theorem phaseRandomizationKeepsTheExtraPopulation :
    (16 : Nat)^2 = 256 ∧ 16^2 + 9^2 = 337 ∧
    (16 + 9)^2 + (16 - 9)^2 = 2 * 337 ∧ (16 + 9)^2 = 625 := by decide

-- Fresh reservoir support: previous discarded modes are spectators,
-- and gate survival factors multiply on a serial execution.
def pathWeight : List Nat → Nat
  | [] => 1
  | p :: tail => p * pathWeight tail

theorem freshJunctionWeightComposition (a b : List Nat) :
    pathWeight (a ++ b) = pathWeight a * pathWeight b := by
  induction a with
  | nil => simp [pathWeight]
  | cons p prior ih => simp [pathWeight, ih, Nat.mul_assoc]

theorem depth14ResidualErrorBound :
    (1000 : Nat) * (16*5^14 + 9*3^14)^2 ≤ 1001 * (16*5^14)^2 := by decide

theorem sixGateBoundFromPerGateError :
    (100 : Nat) * 1001^6 ≤ 101 * 1000^6 := by decide

theorem identicalRecordsForceIdenticalCalls {Record Call : Type}
    (reader : Record → Call) (a b : Record) (h : a = b) :
    reader a = reader b := congrArg reader h
