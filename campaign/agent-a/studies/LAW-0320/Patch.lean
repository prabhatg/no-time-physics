import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
namespace Patch
theorem factor (a n b m : ℝ) (h : a*n=b*m) (x : ℝ) :
    a*n*x^2=b*m*x^2 := by rw [h]

-- Derivatives of the unnormalized first moment and partition sum under a tilt.
theorem response (u v z du dz k : ℝ) (h : du = -k*v) (g : dz = -k*u) :
    du*z-u*dz= -k*(v*z-u^2) := by rw [h,g];ring

theorem sign (v u z k : ℝ) (h : u^2<v*z) (hp : 0<k) :
    -k*(v*z-u^2)<0 := mul_neg_of_neg_of_pos (neg_neg_of_pos hp) (sub_pos.mpr h)

theorem redistribute (x y : ℝ) (h : x+2*y=0) (g : x<0) : 0<y := by linarith

theorem contact (a b k v : ℝ) : (a+k*v)-(b+k*v)=a-b := by ring
end Patch
#print axioms Patch.factor
#print axioms Patch.response
#print axioms Patch.sign
#print axioms Patch.redistribute
#print axioms Patch.contact

theorem Patch.copy_ratio (visible hidden : ℝ) (h : hidden = visible)
    (pos : 0 < visible) : hidden / visible = 1 := by rw [h,div_self (ne_of_gt pos)]

theorem Patch.no_cold_target (visible hidden : ℝ) (h : hidden = visible)
    (pos : 0 < visible) : 5*hidden < 27*visible := by linarith

theorem Patch.common_tilt (w b c : ℝ) (h : b=c) : w*b=w*c := by rw [h]
#print axioms Patch.copy_ratio
#print axioms Patch.no_cold_target
#print axioms Patch.common_tilt
