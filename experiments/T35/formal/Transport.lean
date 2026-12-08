import Std.Tactic
namespace T35

theorem telescoping (a b c g0 g1 g2 g3 : Int) :
    (a + g1 - g0) + (b + g2 - g1) + (c + g3 - g2) =
    a + b + c + (g3 - g0) := by omega

theorem twoSlice (bottom right top left dr dt : Int) :
    (bottom + right + dr) - (left + top + dt) =
    (bottom + right - top - left) + (dr - dt) := by omega

end T35
