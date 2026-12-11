import Lean

-- Integer numerators over a common positive denominator. Each pulse
-- multiplies the denominator and the spectator mode numerator by five.
structure State where
  target : Int
  a : Int
  b : Int
  den : Int
  deriving DecidableEq

def start : State := ⟨1, 0, 0, 1⟩

def pulseA (sign : Int) (q : State) : State :=
  ⟨4*q.target - sign*3*q.a, sign*3*q.target + 4*q.a, 5*q.b, 5*q.den⟩

def pulseB (sign : Int) (q : State) : State :=
  ⟨3*q.target - sign*4*q.b, 5*q.a, sign*4*q.target + 3*q.b, 5*q.den⟩

def freshA2 (sign : Int) (q : State) : State :=
  ⟨4*q.target - sign*3*q.b, 5*q.a, sign*3*q.target + 4*q.b, 5*q.den⟩

theorem exactScaledRotationColumns :
    (4 : Int)^2 + 3^2 = 25 ∧ (3 : Int)^2 + 4^2 = 25 ∧
    (4 : Int) * (-3) + 3*4 = 0 ∧ (3 : Int) * (-4) + 4*3 = 0 := by decide

theorem freshAndReusedSeparate :
    freshA2 (-1) (pulseA 1 start) = ⟨16, 15, -12, 25⟩ ∧
    pulseA (-1) (pulseA 1 start) = ⟨25, 0, 0, 25⟩ := by decide

theorem sameMultisetDifferentPhysicalOrder :
    pulseB (-1) (pulseB 1 (pulseA (-1) (pulseA 1 start))) = ⟨625, 0, 0, 625⟩ ∧
    (pulseB (-1) (pulseA (-1) (pulseB 1 (pulseA 1 start)))).target = 599 ∧
    (pulseB (-1) (pulseA (-1) (pulseB 1 (pulseA 1 start)))).den = 625 := by decide

theorem aliasingCanLeaveVisibleRecordEqual {Record : Type} (project : State → Record)
    (a b : State) (h : project a = project b) (estimate : Record → Int) :
    estimate (project a) = estimate (project b) := congrArg estimate h
