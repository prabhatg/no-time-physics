import Std.Tactic

-- Exact ground-station interval identity valid for integer timestamp units.
theorem filtered_gap (a b la lb : Int) :
    (b + lb) - (a + la) = (b-a) + (lb-la) := by omega
