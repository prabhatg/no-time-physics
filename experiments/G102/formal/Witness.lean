import Lean
namespace G102
abbrev R := Std.Internal.Rat
def t : R := (9:R)/25
def left : R := (2:R)/5
def right : R := (1:R)/5
theorem bond_calibration : (((1-t)*right+t*left)-right)/(left-right)=t := by decide
#print axioms bond_calibration
end G102
