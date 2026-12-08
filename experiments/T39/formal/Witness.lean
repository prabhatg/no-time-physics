import Lean
namespace T39
abbrev R := Std.Internal.Rat
def p : R := (9:R)/25
theorem no_record_six : (1-p)*(1-p)*(1-p)*(1-p)*(1-p)*(1-p) = (16777216:R)/244140625 := by decide
theorem clear_accuracy_above_target : (76648061:R)/97656250 > (65:R)/100 := by decide
#print axioms no_record_six
end T39
