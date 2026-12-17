import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace FiniteExit

theorem transfer (j d b f h g : ℝ) :
    -j + (j-(3*h+g)*d) + (g*d-h*(4*b-f)) = -h*(3*d+4*b-f) := by ring

theorem equilibrium (a b h : ℝ) (hh : h^2 = a+b) :
    (1+4*(a+b))*h^2 = a+b+(4*(a+b))^2/4 := by rw [hh]; ring

/-- Time derivative of the rotating components of the flat control. -/
theorem rotation (q v c s j d g : ℝ) :
    ((v+3*j+g*d)*c - q*s - (-q)*s - v*c = (3*j+g*d)*c) ∧
    ((v+3*j+g*d)*s + q*c + (-q)*c - v*s = (3*j+g*d)*s) := by
  constructor <;> ring

/-- Flat frequency-one transfer, clearing the square of the denominator. -/
theorem gain (g : ℝ) :
    (3+4*g^2)^2 + g^2 = (9+16*g^2)*(1+g^2) := by ring

theorem band (g : ℝ) :
    9*(1+g^2) ≤ 9+16*g^2 ∧ 9+16*g^2 < 16*(1+g^2) := by
  constructor <;> nlinarith [sq_nonneg g]
end FiniteExit

#print axioms FiniteExit.transfer
#print axioms FiniteExit.equilibrium
#print axioms FiniteExit.rotation
#print axioms FiniteExit.gain
#print axioms FiniteExit.band
