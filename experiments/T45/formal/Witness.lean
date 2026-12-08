import Std.Tactic
theorem commonShiftCancels (a b shift offset : Int) :
    (b + shift + offset) - (a + shift) = b + offset - a := by omega
