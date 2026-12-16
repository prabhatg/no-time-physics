import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Evolve
-- Densities and pressures are multiplied by a^4, a>0. D is the reference dust density at a=1.
theorem freeDensity (d a : ℝ) :
    d*a^4 - 4*d*a + 3*d = d*(a-1)^2*(a^2+2*a+3) := by ring
theorem freePressure (d a : ℝ) :
    -d*a^4+d= -d*(a-1)*(a+1)*(a^2+1) := by ring
theorem cancel (d a D X : ℝ) :
    (D*a-4*d)+(X*a^4+d)+3*d=D*a+X*a^4 ∧ -(X*a^4+d)+d= -X*a^4 := by
  constructor <;> ring
theorem surviving (d a D : ℝ) (hd : 0 < d) (ha : 1 ≤ a) (h : D = 18*d) :
    D*a-4*d ≥ 14*d := by nlinarith
-- For a single velocity and scalar pressure, theta denotes expansion.
theorem forces (d theta dd acc grad : ℝ) (he : 3*dd + 4*theta*d=0) :
    3*dd+4*theta*d = 0 ∧ -4*(dd+theta*d) = -dd ∧
    -4*d*acc + grad + (4*d*acc-grad)=0 := by
  exact ⟨he, by linarith, by ring⟩
-- Comoving mass recovery from the vacuum at scale a.
theorem binding (d a D : ℝ) (h : D = 18*d) :
    D*a-4*d - (D-4*d)*a = 4*d*(a-1) ∧ 9*(4*d)=2*D := by
  exact ⟨by ring, by linarith⟩

#print axioms freeDensity
#print axioms freePressure
#print axioms cancel
#print axioms surviving
#print axioms forces
#print axioms binding
end Evolve
