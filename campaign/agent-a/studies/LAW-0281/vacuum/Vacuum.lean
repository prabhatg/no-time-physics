import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Matter
-- Uniform tensor projection. The trace over the nine traceless basis tensors
-- has multiplicities six and three. Both source matrices have squared norm 2.
theorem tracelessSplit (x y : ℝ) :
    6 * (x - (2*x+y)/3) + 3 * (y - (2*x+y)/3) = 0 := by ring
theorem shiftInvariant (x y c : ℝ) : (y+c)-(x+c) = y-x := by ring
-- Scalar weights +1, Dirac weight -4. A Majorana block uses half.
theorem paired (z : ℝ) (f : ℝ → ℝ) :
    f z + f z + f z + f z - 4 * f z = 0 := by ring
theorem majorana (z : ℝ) (f : ℝ → ℝ) :
    f z + f z - 2 * f z = 0 := by ring
-- Supertrace controls each coefficient through the second order of the kernel.
theorem cancelTaylor (u v w t : ℝ) (h0 : u=0) (h2 : v=0) (h4 : w=0) :
    u - t*v + t^2 * w / 2 = 0 := by rw [h0,h2,h4]; ring
-- Equal partner constraints on two real scalars vs one Majorana force degeneracy.
theorem degenerate (x y z : ℝ) (h2 : x+y=2*z)
    (h4 : x^2+y^2=2*z^2) : x=z ∧ y=z := by
  have h : (x-z)^2+(y-z)^2 = 0 := by
    nlinarith [congrArg (fun t : ℝ => t*z) h2]
  have hx : (x-z)^2 = 0 := by nlinarith [sq_nonneg (y-z), sq_nonneg (x-z)]
  have hz := sq_eq_zero_iff.mp hx
  constructor <;> linarith
theorem newton (ξ I : ℝ) :
    4 * (1-6*ξ) * I + 2*I = (6-24*ξ)*I := by ring
theorem sign (ξ I : ℝ) (hi : 0 < I) :
    0 < (6-24*ξ)*I ↔ ξ < 1/4 := by
  rw [mul_pos_iff_of_pos_right hi]
  constructor <;> intro h <;> linarith
theorem twoMass (a b x y : ℝ) (hne : x ≠ y) (h : a+b=0)
    (g : a*x+b*y=0) : a=0 ∧ b=0 := by
  have ht : a*(x-y) = 0 := by nlinarith [congrArg (fun t : ℝ => t*y) h]
  have ha := (mul_eq_zero.mp ht).resolve_right (sub_ne_zero.mpr hne)
  exact ⟨ha,by linarith⟩
theorem threeMass (u : ℝ) : 2*u - 3*(2*u) + 4*u = 0 := by ring
theorem finite (u k l : ℝ) :
    2*u*k - 3*(2*u)*(k+l) + (4*u)*(k+2*l) = 2*u*l := by ring
-- No net curvature weight of either sign is forced by zero vacuum energy.
theorem signedChoice (r : ℝ) : 6-24*((6-r)/24)=r := by ring
end Matter
#print axioms Matter.tracelessSplit
#print axioms Matter.shiftInvariant
#print axioms Matter.paired
#print axioms Matter.majorana
#print axioms Matter.cancelTaylor
#print axioms Matter.degenerate
#print axioms Matter.newton
#print axioms Matter.sign
#print axioms Matter.twoMass
#print axioms Matter.threeMass
#print axioms Matter.finite
#print axioms Matter.signedChoice
