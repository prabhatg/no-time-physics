import Std
/- Additional scale challenge. The amplitudes U and V denote the predicted
   energies at a calibration temperature, represented in a common rational
   unit after clearing denominators. Equal positive energies at calibration
   cannot retain equality under temperature doubling. -/
namespace Thermal
theorem doubling_discriminates (U V : Nat) (h : 0 < U) (cal : U = V) :
    8 * U < 16 * V := by omega

/- At common nonnegative rational planar momentum variable d, rescale the
   linear equations by common denominators. a is the positive coefficient
   proportional to d+2. s is the first-layer response of the fixed scalar,
   g is that of the two-interior-layer film. u is the positive neighbor
   contribution after scaling. -/
theorem second_layer_increases_response (a s g u source : Nat)
    (scalar : a*s = source) (film : a*g = source+u) (positive : 0 < u) :
    s < g := by
  have larger : a*s < a*g := by omega
  apply Nat.lt_of_not_ge
  intro ge
  exact Nat.not_le_of_gt larger (Nat.mul_le_mul_left a ge)
end Thermal
#print axioms Thermal.doubling_discriminates
#print axioms Thermal.second_layer_increases_response

namespace Thermal
/- For a cleared positive static pole equation chi = K*p + H,
  p = 4*sinh(kappa/2)^2, H is the entire dispersive contribution
  evaluated there. H>0 is a hypothesis on the real calculation. -/
theorem below_local_pole (K p localP H chi : Nat)
    (localEq : K*localP = chi) (poleEq : K*p + H = chi)
    (dispersive : 0 < H) : p < localP := by
  have cmp : K*p < K*localP := by omega
  apply Nat.lt_of_not_ge
  intro ge
  exact Nat.not_le_of_gt cmp (Nat.mul_le_mul_left K ge)

/- Each term p/(B-p) is strictly increasing below threshold. -/
theorem rising_term (a b B : Nat) (ab : a < b) (thr : b < B) :
    a*(B-b) < b*(B-a) := by
  have h : a*(B-b) < b*(B-b) := Nat.mul_lt_mul_of_pos_right ab (by omega)
  have g : b*(B-b) ≤ b*(B-a) := Nat.mul_le_mul_left b (by omega)
  exact Nat.lt_of_lt_of_le h g
end Thermal
#print axioms Thermal.below_local_pole
#print axioms Thermal.rising_term
