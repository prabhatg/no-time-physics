import Lean
namespace T38
abbrev R := Std.Internal.Rat
def e : R := (9:R)/25
def p : R := (2:R)/5
theorem calibrated_ratio : (p*e)/((1-p)*e) = (2:R)/3 := by decide
theorem first_ground : p*e = (18:R)/125 := by decide
#print axioms calibrated_ratio
end T38
