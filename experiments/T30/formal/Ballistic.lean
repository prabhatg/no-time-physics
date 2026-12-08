import Lean

namespace T30
abbrev R := Std.Internal.Rat

-- The parity sectors of each packet have squared weights 45 and 40 out of 85.
def sameParity : R := ((45:R)/85)*((45:R)/85) + ((40:R)/85)*((40:R)/85)
def flip : R := sameParity*((4:R)/5)*((4:R)/5)
theorem contact_prob : sameParity = (145:R)/289 := by decide
theorem reversed_partner : flip = (464:R)/1445 := by decide
theorem positive_correlation : flip*(1-flip) > (1:R)/20 := by decide

#print axioms contact_prob
#print axioms reversed_partner
#print axioms positive_correlation
end T30
