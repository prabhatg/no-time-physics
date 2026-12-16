import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
namespace EFT
-- Inverse contact for an attractive -g potential. Define T=-(inverse-G)^(-1).
theorem running (inv G d : ℝ) : (inv+d)-(G+d)=inv-G := by ring
theorem shift (pi a m c : ℝ) (p : 0<pi) (q : 0<a) (r : 0<m) :
    -(4*pi*a*c)*(m*a)^3/pi/(m*a^2/2) = -8*c*m^2*a^2 := by
  field_simp
  ring
#print axioms running
#print axioms shift
end EFT
