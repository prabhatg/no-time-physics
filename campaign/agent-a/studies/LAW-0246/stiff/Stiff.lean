import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Stiff
-- K and R are nonnegative densities. Theta=R/K at onset.
theorem trace (K R : ℝ) : (K + R) - 3*(K + R/3) = -2*K := by ring

-- A kinetic-dominated start (K >= 9 R), equality at expansion factor a,
-- separate redshifting. The short candidate has a² < 1.003.
theorem long (K R a : ℝ) (pos : 0 < R) (dom : 9*R ≤ K)
    (eq : R*a^2 = K) : 9 ≤ a^2 := by
  by_contra! h
  nlinarith [mul_lt_mul_of_pos_left h pos]

-- Conditional algebra for z''/(a²z), with Φ=1+Y and s=(d²Φ/dt²)/m².
-- Cleared denominators multiplied by 4Φ².
theorem pump (y v h s p K : ℝ) (phi : p=1+y) (ode : s= -3*h*v-y-2*K) :
    2*p^2*y + 4*p*h*v + 2*p*(s+h*v) - v^2 =
      2*p*y^2 - 4*p*K - v^2 := by
  rw [phi,ode]
  ring

theorem budget (A B X : ℝ) (pos : 0 < A) (lim : A*(X-1) ≤ B) :
    X ≤ 1+B/A := by
  have h : X-1 ≤ B/A := by
    apply (le_div_iff₀ pos).mpr
    rw [mul_comm]
    exact lim
  linarith

#print axioms trace
#print axioms long
#print axioms pump
#print axioms budget
end Stiff
