import Lean

def area (t x : Int) : Int := (t+x)*(t-x)

theorem sameEndpointsAndTotalArea :
    (80 : Int) + (-80) + 10 + (-10) = 70 + (-70) + 40 + (-40) ∧
    area 81 80 + area 81 (-80) + area 81 10 + area 81 (-10) =
    area 81 70 + area 81 (-70) + area 81 40 + area 81 (-40) := by decide

-- These integer brackets imply disjoint 1% bands for the positive roots.
theorem separatedIntervalBrackets :
    area 81 80 < 13^2 ∧ area 81 10 < 81^2 ∧
    (40 : Int)^2 < area 81 70 ∧ (70 : Int)^2 < area 81 40 ∧
    101 * (2*(13+81) : Int) < 99 * (2*(40+70) : Int) := by decide

theorem straightSubdivisionAreaLaw :
    (2 : Nat)^2 * (243+240) * (243-240) = (486+480) * (486-480) ∧
    (3 : Nat)^2 * (162+160) * (162-160) = (486+480) * (486-480) := by decide

theorem sameViewSameCall {Record Call : Type}
    (reader : Record → Call) (a b : Record) (h : a = b) :
    reader a = reader b := congrArg reader h
