import Lean
namespace G101
abbrev R := Std.Internal.Rat
def t : R := (16:R)/25
def r : R := (9:R)/25
theorem bose_witness : (t-r)*(t-r) = (49:R)/625 := by decide
theorem fermi_witness : (t+r)*(t+r) = (1:R) := by decide
theorem distinguishable : t*t+r*r = (337:R)/625 := by decide
#print axioms bose_witness
end G101
