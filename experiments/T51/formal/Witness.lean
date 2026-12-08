import Std.Tactic

namespace T51
-- Sudden quarter-cycle occupation from the squared difference of frequency ratios.
theorem quarterNumber : (132917841:Int)*4*(64*125)^2
= (64^2-125^2)^2*(256000000:Int) := by decide
end T51
