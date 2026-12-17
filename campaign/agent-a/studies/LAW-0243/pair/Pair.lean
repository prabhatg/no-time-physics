import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Pair
-- Real oscillator, t=absolute matrix element from the ground to two quanta
theorem strength (w t : ℝ) (hw : 0 < w) (h : t^2 = 2*w^2) :
    2*t^2/(2*w) = 2*w := by
  rw [h]
  field_simp
  ring

theorem inverse (w : ℝ) (hw : 0 < w) :
    (2*w)/(2*w)^2 = 1/(2*w) := by
  field_simp
  ring

theorem convex (x : ℝ) : 0 < 1+x+x^2/2 := by
  nlinarith [sq_nonneg (x+1)]

-- kinetic + potential + bond prestress response
theorem vertex (h x : ℝ) :
    x + (1+h/2)*x = 2*x*(1+h/4) := by ring

theorem null (x h : ℝ) (hx : 0 < x) (hh : x*(1+h/4)=0) : h = -4 := by
  have q := (mul_eq_zero.mp hh).resolve_left hx.ne'
  linarith

theorem dimer (h : ℝ) : 1+h/4+h/12 = 1+h/3 := by ring

theorem calibration (a b s x : ℝ) (hs : a+4*b=s) (hx : 2*a+4*b=x) :
    4*a=4*(x-s) ∧ b=(2*s-x)/4 := by constructor <;> linarith

#print axioms strength
#print axioms inverse
#print axioms convex
#print axioms vertex
#print axioms null
#print axioms dimer
#print axioms calibration
end Pair
