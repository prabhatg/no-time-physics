import Std.Tactic

namespace TwoSpeedRuler

/-- On an integer calibration grid, two unwrapped delays identify the length and wait. -/
theorem two_speed_unique (l w l' w' : Int)
    (fast : w + 2*l = w' + 2*l')
    (slow : w + 4*l = w' + 4*l') :
    l = l' ∧ w = w' := by
  constructor <;> omega

end TwoSpeedRuler
