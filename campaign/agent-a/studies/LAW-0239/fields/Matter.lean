import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Matter

theorem stationary (z k v x : ℝ) (hs : x = 2*z*(k+v-k*z^2)) :
    x + 2*z*(k*(z^2-1)-v)=0 := by linarith

theorem timeCone (u t c : ℝ) (hx : t < u) (hd : 3*u < 5*t)
    (hc : c*(5*t-3*u)=3*t-u) : 1 < c := by
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hd.le)]

theorem spaceCone (u t c : ℝ) (hu : 0<u) (hx : u<t)
    (hc : c*(3*t-u)=5*t-3*u) : 1 < c := by
  by_contra! h
  have hd : 0≤3*t-u := by linarith
  nlinarith [mul_le_mul_of_nonneg_right h hd]

theorem detSymbol (x a b d : ℝ) :
    (x+d*a^2)*(x+d*b^2)-(d*a*b)^2=x*(x+d*(a^2+b^2)) := by ring

theorem balanced (e c : ℝ) (hl : 0<e) (hu : e<1)
    (hc : c*(1-e)=1+e) : 1<c := by
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_right h (sub_nonneg.mpr hu.le)]

theorem dustControl (k r q d : ℝ) (hr : 0<r) (hk : r < -k)
    (hq : 4*k*q=4*k+r) (hd : d*(16*q*k+3*r)=r) : d<0 := by
  by_contra! h
  have neg : 16*q*k+3*r≤0 := by linarith
  linarith [mul_nonpos_of_nonneg_of_nonpos h neg]

theorem noJointSign (j k d b : ℝ) (hj : j≠0) (hk : k≠0)
    (hd : 4*k*d=j^2) (hb : k*b= -(j^2)) : d<0 ∨ b<0 := by
  by_contra! h
  have eq : k*(4*d+b)=0 := by linarith
  have hzero := (mul_eq_zero.mp eq).resolve_left hk
  have hd0 : d=0 := by linarith
  rw [hd0] at hd
  linarith [sq_pos_of_ne_zero hj]

theorem correction (k j b : ℝ) (hk : 0<k) (hb : k*b>j^2) (x : ℝ)
    (hx : k*x=k*b-j^2) : 0<x := by
  by_contra! h
  linarith [mul_nonpos_of_nonneg_of_nonpos hk.le h]

#print axioms stationary
#print axioms timeCone
#print axioms spaceCone
#print axioms detSymbol
#print axioms balanced
#print axioms dustControl
#print axioms noJointSign
#print axioms correction
end Matter
