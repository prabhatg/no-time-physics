import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Angle
theorem kinetic (x y p q : ℝ) :
 (x*p+y*q)^2+(x*q-y*p)^2=(x^2+y^2)*(p^2+q^2) := by ring
theorem radial (x y p q r a b : ℝ) (h : r=x^2+y^2)
    (ha : r*a=(x*p+y*q)^2) (hb : r*b=(x*q-y*p)^2) :
    r*(a+b)=r*(p^2+q^2) := by
  rw [mul_add,ha,hb,h,kinetic]
theorem bond (x y u v r s : ℝ)
    (h : r^2=x^2+y^2) (k : s^2=u^2+v^2) :
    (x-u)^2+(y-v)^2=(r-s)^2+2*(r*s-x*u-y*v) := by
  linear_combination -h-k
theorem chord (x y u v r s : ℝ)
    (h : r^2=x^2+y^2) (k : s^2=u^2+v^2) (l : 0 ≤ r*s) :
    x*u+y*v ≤ r*s := by
  have f : (x*u+y*v)^2 ≤ (r*s)^2 := by
    rw [mul_pow,h,k]
    nlinarith [sq_nonneg (x*v-y*u)]
  nlinarith
theorem antipode (x y : ℝ) :
 (x - (-x))^2+(y - (-y))^2=4*(x^2+y^2) := by ring
theorem torque (x y t : ℝ) : x*(t*y)-y*(t*x)=0 := by ring
theorem bondTorque (x y u v : ℝ) :
    x*(v-y)-y*(u-x)+u*(y-v)-v*(x-u)=0 := by ring
theorem drag (x y p q g : ℝ) :
    x*(-g*q)-y*(-g*p) = -g*(x*q-y*p) := by ring
theorem split (x y p q t : ℝ) :
 (x+t*p)*q-(y+t*q)*p=x*q-y*p := by ring
theorem tangent (x v y t : ℝ) :
    (x^2+t^2*y^2)*v*y - x^2*v*y=t^2*y^3*v := by ring
theorem invariant (x y : ℝ) : (x+y)^2-4*x*y=(x-y)^2 := by ring
theorem budget (r u k d e : ℝ) (p : r=k+d+u)
    (h : e ≤ k+d) (g : 0 ≤ u) : e ≤ r := by linarith
theorem ratio (n x c d : ℝ) (h : n*(1-x)=c*x) (a : 0 ≤ 1-x)
    (b : n ≤ d) : c*x ≤ d*(1-x) := by
  rw [←h];exact mul_le_mul_of_nonneg_right b a
end Angle
#print axioms Angle.kinetic
#print axioms Angle.radial
#print axioms Angle.bond
#print axioms Angle.chord
#print axioms Angle.antipode
#print axioms Angle.torque
#print axioms Angle.bondTorque
#print axioms Angle.drag
#print axioms Angle.split
#print axioms Angle.tangent
#print axioms Angle.invariant
#print axioms Angle.budget
#print axioms Angle.ratio
