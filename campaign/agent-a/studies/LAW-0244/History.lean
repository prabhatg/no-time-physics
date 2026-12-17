import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace History
-- Identities of the nonlinear perturbation, at a common thermal section.
theorem rate (h hb Y A w z B : ℝ)
    (hc : (A+w)*h^2+h*z=B+(2*Y*w+w^2)/4)
    (hf : A*hb^2=B) :
    (A+w)*(h^2-hb^2)=w*((2*Y+w)/4-hb^2)-h*z := by
  linarith

theorem defect (r F dF ddF p dp ddp b : ℝ)
    (hp : p= -r*(ddF+dF)-F*dF/2) :
    p+b*(ddF+dF+ddp+dp)+(F+p)*(dF+dp)/2 =
    r*(ddp+dp)+(b-r)*(ddF+dF+ddp+dp)+(p*dF+(F+p)*dp)/2 := by
  rw [hp]
  ring

theorem energy (w z h dh c d R : ℝ) :
    let dz := -(1+c)*w-(3-d)*h*z-R
    2*w*z+2*z*dz+3*dh*w*z+3*h*(z*z+w*dz)+3*h*(w^2+z^2+3*h*w*z) =
    3*dh*w*z-(2*z+3*h*w)*(c*w-d*h*z+R) := by
  dsimp
  ring

theorem coercive (w z h : ℝ) (ha : 0 ≤ h) (hb : h ≤ 1/180) :
    99/100*(w^2+z^2) ≤ w^2+z^2+3*h*w*z ∧
    w^2+z^2+3*h*w*z ≤ 101/100*(w^2+z^2) := by
  have h1 := mul_nonneg ha (sq_nonneg (w-z))
  have h2 := mul_nonneg ha (sq_nonneg (w+z))
  have h3 := mul_nonneg (sub_nonneg.mpr hb) (add_nonneg (sq_nonneg w) (sq_nonneg z))
  constructor <;> nlinarith

theorem phasor (x y a : ℝ) :
    (x+a)^2+y^2 = x^2+y^2+2*a*x+a^2 := by ring

theorem disk (x y a r : ℝ) (hr : 0 ≤ r) (ha : r ≤ a)
    (he : x^2+y^2 ≤ r^2) :
    (a-r)^2 ≤ (x+a)^2+y^2 ∧ (x+a)^2+y^2 ≤ (a+r)^2 := by
  have hl : -r ≤ x := by nlinarith [sq_nonneg y]
  have hu : x ≤ r := by nlinarith [sq_nonneg y]
  constructor
  · nlinarith [mul_nonneg (show 0 ≤ 2*a+x-r by linarith) (show 0 ≤ x+r by linarith),
              sq_nonneg y]
  · nlinarith [mul_nonneg (show 0 ≤ a by linarith) (sub_nonneg.mpr hu)]

theorem contrast (a b x y t : ℝ) :
    (a+b)*(a*(x-t)^2+b*(y+t)^2) =
    a*b*(x+y)^2+(a*x-b*y-(a+b)*t)^2 := by ring

theorem vacuum (R m L : ℝ) (hm : m ≠ 0) :
    R*(1+R/(3*m^2))-2*(R+R^2/(6*m^2)-2*L) = 4*L-R := by
  field_simp
  ring

-- Cross multiplication of the two two-pole susceptibilities after swapping gradients.
theorem swap (a b u v : ℝ) :
    (a+u)*(b+v)-(a+v)*(b+u) = (a-b)*(v-u) := by ring

theorem speedCap (u v a b : ℝ) (ha : 0<a) (hb : 0<b)
    (hu : u ≤ 1) (hv : v ≤ 1) (h : a*u+b*v=a+b) : u=1 ∧ v=1 := by
  have x := mul_nonneg ha.le (sub_nonneg.mpr hu)
  have y := mul_nonneg hb.le (sub_nonneg.mpr hv)
  constructor
  · by_contra hn
    have := mul_pos ha (sub_pos.mpr (lt_of_le_of_ne hu hn))
    linarith
  · by_contra hn
    have := mul_pos hb (sub_pos.mpr (lt_of_le_of_ne hv hn))
    linarith

#print axioms rate
#print axioms defect
#print axioms energy
#print axioms coercive
#print axioms phasor
#print axioms disk
#print axioms contrast
#print axioms vacuum
#print axioms swap
#print axioms speedCap
end History
