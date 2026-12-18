import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
namespace Shear

theorem shift (u p q : ℝ) : (1-u)*p^2 + u*(p+q)^2 =
    (p+u*q)^2 + u*(1-u)*q^2 := by ring

-- Normalized trace of opposite Fourier insertions. The spin block is
-- [[c,a],[a,-c]], multiplied by i*q. Its square has diagonal a²+c².
theorem spinProduct (a c q : ℝ) :
    ((a^2-c^2)^2 + q^2*((-c/2)^2+(a/2)^2)) =
    a^4 + c^4 - 2*a^2*c^2 + (q^2/4)*(a^2+c^2) := by ring

theorem spinMix (a c : ℝ) :
    c*a + a*(-c)=0 ∧ c*c+a*a=(-c)*(-c)+a*a := by
  constructor <;> ring

-- Input Gaussian moments for t=1. Spin multiplicity 4.
theorem variation (m2 m4 x f : ℝ) (h2 : m2=1/2) (h4 : m4=3/4) :
    4*(-(2*m2)+(2*m4-2*m2^2+x/4*(2*m2))*f)=(4+x)*f-4 := by
  rw [h2,h4]; ring

theorem parts (u x : ℝ) :
    1-(u-1/2)*x*(1-2*u)=1+x/2-2*x*(u*(1-u)) := by ring

theorem crossing (x f df : ℝ) (hx : x ≠ 0) (root : (4+x)*f=4)
    (ode : 2*x*df=1-(1+x/2)*f) :
    2*(4+x)*(f+(4+x)*df)=4-x := by
  apply mul_left_cancel₀ hx
  calc
    _ = x*(4-x) + (4+x)^2*(2*x*df-(1-(1+x/2)*f)) -
        (4+x+x^2/2)*((4+x)*f-4) := by ring
    _ = _ := by rw [ode,root]; ring

theorem negativeCrossing (x d : ℝ) (hx : x>4) (e : 2*(4+x)*d=4-x) : d<0 := by
  by_contra! h
  have hh := mul_nonneg (show 0 ≤ 2*(4+x) by linarith) h
  linarith

#print axioms shift
#print axioms spinProduct
#print axioms spinMix
#print axioms variation
#print axioms parts
#print axioms crossing
#print axioms negativeCrossing
end Shear
