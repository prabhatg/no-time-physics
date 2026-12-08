import Std.Tactic
/-- In doubled integer signal units, an opposite-bias pair removes the offset. -/
theorem remove_offset (c v x : Int) :
  (c+x)+(c+x)-((c+v)+(c-v)) = x+x := by omega
