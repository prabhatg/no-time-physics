import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NeutralTurns

-- Eigenvalues are squared frequencies divided by the squared homogeneous gap.
theorem doublet (q d r : ℝ)
    (hr : r^2 = 1/4 + (1-d)*q) :
    (q+1/2-r)+(q+1/2+r) = 2*q+1 ∧
    (q+1/2-r)*(q+1/2+r) = q*(q+d) := by
  constructor
  · ring
  · linear_combination -hr

theorem invert (L U q p d b : ℝ) (hq : q > 0)
    (a : L + U = 2*q+1) (a' : L + U = 2*p+1)
    (c : L*U = q*(q+d)) (c' : L*U = p*(p+b)) :
    q = p ∧ d = b := by
  have h : q = p := by linarith
  subst p
  have k : q * (q+d) = q * (q+b) := c.symm.trans c'
  have f := mul_left_cancel₀ hq.ne' k
  exact ⟨rfl, by linarith⟩

theorem clock (M2 m2 H d : ℝ) (gap : M2 = 4*m2+6*H)
    (h : d*M2 = 2*H) : (1-3*d)*M2 = 4*m2 := by
  linear_combination gap - 3*h

theorem shape (n L W Y : ℝ) :
    n*(L*(2*W)*(Y/2)) = n*(L*W*Y) := by ring

end NeutralTurns

#print axioms NeutralTurns.doublet
#print axioms NeutralTurns.invert
#print axioms NeutralTurns.clock
#print axioms NeutralTurns.shape
