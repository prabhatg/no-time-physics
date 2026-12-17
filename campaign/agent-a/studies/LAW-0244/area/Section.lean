import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace SectionArea

-- W is the reduced Legendre potential. Independent partials W_Φ and R/(6m²).
theorem generalTrace (h R W : ℝ) (hw : W = R) :
    (W/h^2-1) + (-R/h^2-2) = -3 := by
  rw [hw]
  ring

-- Ratio of the sections, including a common entropy production factor D.
theorem production (Ai Af si sf E D : ℝ)
    (hA : E*Af = Ai) (hs : E*sf = D*si) :
    D*si*Af = sf*Ai := by
  rw [←hs, ←hA]
  ring

-- d(q,w)/d(y,v), with a the positive fourth root of Phi.
theorem shellDet (a y : ℝ) (ha : a ≠ 0) :
    (1/a - y/(4*a^5))*(1/a^3) = (1-y/(4*a^4))/a^4 := by
  field_simp
  ring

-- Difference of Hubble roots at matched energy, R is the discriminant root.
theorem weight (P h V R : ℝ) (hp : P ≠ 0) (hr : R ≠ 0)
    (he : 2*P*h+V=R) :
    h/R = (1-V/R)/(2*P) := by
  field_simp
  nlinarith [congrArg (fun t => t*R) he]

-- Odd term cancels at centered velocity on each two-point fiber.
theorem pair (V R z : ℝ) :
    (1-V/R)/(2*z)+(1-(-V)/R)/(2*z) = 1/z := by
  rw [←add_div]
  have hw : 1-V/R+(1-(-V)/R) = 2 := by ring
  rw [hw]
  rw [mul_comm 2 z, ←div_div, div_right_comm]
  norm_num

-- Given a bound d on |y/(4Phi)|, bound the relative excess in inverse Jacobian.
theorem inverseBound (z d : ℝ) (h : z ≤ d) (hd : d < 1) :
    (1:ℝ)/(1-z) ≤ 1/(1-d) :=
  one_div_le_one_div_of_le (by linarith) (by linarith)

end SectionArea
#print axioms SectionArea.generalTrace
#print axioms SectionArea.production
#print axioms SectionArea.shellDet
#print axioms SectionArea.weight
#print axioms SectionArea.pair
#print axioms SectionArea.inverseBound
