import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Bridge

theorem conserve (a b : ℝ) : a+b+(-a-b)=0 := by ring

theorem entropy (k a b : ℝ) (h : 0≤k) (p : 0≤a) (q : 0≤b) :
    0 ≤ k*(a^4-b^4)*(a-b) := by
  rw [show k*(a^4-b^4)*(a-b)=k*(a-b)^2*(a+b)*(a^2+b^2) by ring]
  positivity

theorem maximum (a b p q y : ℝ) (hp : 0≤p) (hq : 0≤q)
    (h : a≤y) (u : b≤y) : p*(a-y)+q*(b-y) ≤ 0 :=
  add_nonpos (mul_nonpos_of_nonneg_of_nonpos hp (sub_nonpos.mpr h))
    (mul_nonpos_of_nonneg_of_nonpos hq (sub_nonpos.mpr u))

theorem heatcap (w y k z g : ℝ) (hk : 0≤k)
    (h : 4*g*z=k*(y-w^4)) : 4*g*z≤k*y := by
  nlinarith [mul_nonneg hk (show 0≤w^4 by positivity)]

theorem opacity (a b g x u : ℝ) (h : 4*g*x≤a) (v : b*a≤u) (p : 0≤b) :
    b*(4*g*x)≤u := le_trans (mul_le_mul_of_nonneg_left h p) v

theorem cubic (x : ℝ) (h : 0≤x) (k : x≤1) : x^4≤x^3 := by
  nlinarith [mul_nonneg (show 0≤x^3 by positivity) (sub_nonneg.mpr k)]

theorem color (p : ℝ) : (8*p/2)^2/256=p^2/16 := by ring

theorem identical (a b c s : ℝ) (h : c^2+s^2=1) :
    (a*c+b*s)^2+(a*s-b*c)^2=a^2+b^2 := by
  calc
    _=(a^2+b^2)*(c^2+s^2) := by ring
    _=_ := by rw [h,mul_one]

theorem budget (v w u c e t : ℝ) (h : v+w+u=1) :
   c*u+e*w<t*v ↔ (c+t)*u+(e+t)*w<t := by
  rw [show v=1-w-u by linarith]
  constructor <;> intro i <;> linarith
#print axioms conserve
#print axioms entropy
#print axioms maximum
#print axioms heatcap
#print axioms opacity
#print axioms cubic
#print axioms color
#print axioms identical
#print axioms budget
end Bridge
