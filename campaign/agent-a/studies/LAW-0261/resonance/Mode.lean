import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Pump

-- a=volume, v=homogeneous velocity, w=acceleration, b=radial variation, z=b'.
-- g=friction, j=friction derivative, d=radial curvature and q=physical momentum squared.
theorem current (a v w b z : ℝ → ℝ) (s g j d q : ℝ)
    (D : (ℝ → ℝ) → ℝ)
    (prod : ∀ u v, D (u*v) = D u * v s + u s * D v)
    (sub : ∀ u v, D (u-v) = D u - D v)
    (ha : D a = g * a s)
    (hv : D v = w s)
    (hw : D w = -(d+j)*v s - g*w s)
    (hb : D b = z s)
    (hz : D z = -(d+q)*b s - g*z s) :
    D (a*(w*b-v*z)) = a s * (q-j)*v s*b s := by
  rw [prod, sub, prod, prod, ha, hv, hw, hb, hz]
  simp only [Pi.sub_apply, Pi.mul_apply]
  ring

theorem curvatures (x : ℝ) :
    8*x^2*(3-7*x^4) - 8*x^2*(1-x^4)=16*x^2*(1-3*x^4) := by ring

theorem angular (x v g : ℝ) :
    (8*x^3*(1-x^4)-g*v)+g*v-8*x^2*(1-x^4)*x=0 := by ring

theorem shift (a v w t : ℝ) : a*(w*(v*t)-v*(w*t))=0 := by ring

theorem turn (a v w b z x g : ℝ) (hv : v=0) (hw : w=8*x^3*(1-x^4)-g*v) :
    a*(w*b-v*z)*x=8*a*x^4*(1-x^4)*b := by
  rw [hw,hv]
  ring

theorem forceEnergy (x v g h d r : ℝ) (hg : g=3*h+d) :
    v*(8*x^3*(1-x^4)-g*v)-8*x^3*(1-x^4)*v + d*v^2-4*h*r =
    -h*(3*v^2+4*r) := by rw [hg]; ring

theorem metricLoss (u v : ℝ) (hu : 0 < u) : 0 < u^2+3*v^2 := by
  nlinarith [mul_pos hu hu, sq_nonneg v]

theorem flag (r b y s : ℝ) (hr : 0 < r) (hy : 0 ≤ y) (hb : b ≤ r)
    (hs : s ≤ b*y) (hp : r < s) : 1 < y := by
  by_contra! h
  have a := mul_le_mul_of_nonneg_right hb hy
  have c := mul_le_mul_of_nonneg_left h hr.le
  nlinarith

#print axioms current
#print axioms curvatures
#print axioms angular
#print axioms shift
#print axioms turn
#print axioms forceEnergy
#print axioms metricLoss
#print axioms flag
end Pump
