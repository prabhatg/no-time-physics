import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Endpoint
theorem seed (q p : ℝ) :
  4-(4*(1-q^2)^2-4*p^2/3) = 4*q^2*(2-q^2)+4*p^2/3 := by ring
theorem fluid (p a q h g b : ℝ) (hp : a = 3*q*(1-q^2)-(3*h+g)*p) :
  -4*q*(1-q^2)*p+4*p*a/3+4*g*p^2/3-4*h*b = -4*h*(p^2+b) := by rw [hp]; ring
theorem shift (u v s w : ℝ) (hv : w=v-u*s) (hu : u ≠ 0) :
    v/u - s = w/u := by rw [hv,sub_div,mul_div_cancel_left₀ _ hu]
theorem norm (z w zt wt u h j D : ℝ)
    (ha : u*zt=w) (hb : u*wt= -z-3*u*h*w-u^2*D) :
    2*z*zt+2*w*wt+3*u*j*z*w+3*u*h*(zt*w+z*wt)+3*h*(z^2+w^2+3*u*h*z*w)
      = u*(3*j*z*w-2*D*w-3*u*h*D*z) := by
  have aux : z*zt+w*wt= -3*h*w^2-u*D*w := by
    by_cases hz : u=0
    · have hw : w=0 := by rw [hz] at ha;linarith
      have hh : z=0 := by rw [hz] at hb;linarith
      rw [hw,hh];ring
    · apply mul_left_cancel₀ hz
      linear_combination z*ha + w*hb
  linear_combination 2*aux + (3*h*w)*ha + (3*h*z)*hb
theorem sandwich (z w : ℝ) : -(z^2+w^2) ≤ 2*z*w ∧ 2*z*w ≤ z^2+w^2 := by
  constructor
  · nlinarith [sq_nonneg (z+w)]
  · nlinarith [sq_nonneg (z-w)]
theorem surviving (init weight E δ : ℝ) (h : |weight*E-init^2| ≤ δ)
    (hδ : δ ≤ init^2/2) : init^2/2 ≤ weight*E := by
  linarith [(abs_le.mp h).1]
end Endpoint
#print axioms Endpoint.seed
#print axioms Endpoint.fluid
#print axioms Endpoint.shift
#print axioms Endpoint.norm
#print axioms Endpoint.sandwich
#print axioms Endpoint.surviving
