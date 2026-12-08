import Lean

namespace Pooled
abbrev R := Std.Internal.Rat
-- Real and imaginary parts of (1-y^2)/(1+i*y)^2, y = g/(4 sin k).
def realF (y : R) := (1-y*y)*(1-y*y)/((1+y*y)*(1+y*y))
def imagF (y : R) := -2*y*(1-y*y)/((1+y*y)*(1+y*y))
def test (y : R) := 3 - 4*imagF y - 2*realF (2*y)

theorem observed_im : imagF 2 = (12:R)/25 := by decide
theorem observed_re : realF 4 = (225:R)/289 := by decide
theorem witness_value : test 2 = -(3447:R)/7225 := by decide
theorem strict_violation : test 2 < 0 := by decide

end Pooled
#print axioms Pooled.observed_im
#print axioms Pooled.observed_re
#print axioms Pooled.witness_value
#print axioms Pooled.strict_violation
