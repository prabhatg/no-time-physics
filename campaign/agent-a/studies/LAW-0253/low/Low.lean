import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Low
theorem drive (h hp l d dd : ℝ) :
 -(hp * (-l*d) + h*h*l*((4-d)*d+l*dd)) + 3*h*h*l*d =
 (hp-h*h*(1-d))*l*d-h*h*l*l*dd := by ring

noncomputable def Z (q w h f : ℝ) := q*q+w*w+3*h*q*w-q^3/2-3*f*q^2/4
theorem transport (q w h f fp P : ℝ) :
 let wp := -q-3*h*w+P
 let hp := (q+f)/2-2*h*h
 2*q*w+2*w*wp+3*(hp*q*w+h*w*w+h*q*wp)-3*q*q*w/2
 -3*(fp*q*q+2*f*q*w)/4+3*h*Z q w h f =
 -6*h*h*q*w-3*h*q^3/2-9*h*f*q^2/4-3*fp*q*q/4+(2*w+3*h*q)*P := by
 unfold Z
 ring

theorem pressure (C b F T s R : ℝ)
 (hs : 3*T*s=4*b-F) (ha : 4*s*R=(4*b-F)^2) :
 4*s*(4*C*R-3*C*T*(4*b-F))=0 := by
 calc
  _ = 4*C*(4*s*R)-4*C*(3*T*s)*(4*b-F) := by ring
  _ = _ := by rw [hs, ha]; ring

theorem constraint (h v y b : ℝ) (hc : (1+y)*h^2+h*v=b+y^2/4) :
 4*(1+y)*h^2+4*h*v-4*b=y*y := by rw [show 4*(1+y)*h^2=4*((1+y)*h^2) by ring]; linear_combination 4*hc
end Low
#print axioms Low.drive
#print axioms Low.transport
#print axioms Low.pressure
#print axioms Low.constraint
