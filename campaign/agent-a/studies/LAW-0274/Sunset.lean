import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Projection
theorem tracefree (a g t c : ℝ) :
    (a-c*g)-(t-4*c)*g/4 = a-t*g/4 := by ring
theorem change (a b c : ℝ) : (a+c)-(b+c)=a-b := by ring
theorem spectator (m : ℝ) : (m^4 + 0*1 : ℝ) - (m^4 + 0*0)=0 := by ring
theorem budget (x k : ℝ) (hx : 4160 ≤ x) (hk : 1/4160^2 < k) :
    1 < k*x^2 := by
  have h : (4160:ℝ)^2 ≤ x^2 := by nlinarith
  have hp : 0 < k := by linarith
  nlinarith [mul_le_mul_of_nonneg_left h hp.le]
theorem barrier (u X n : ℝ) (hu : u=4) (hx : X<1)
    (hn : n=3*(1-X)/2+X*u/4) : 0 < u*(3+n-u) := by
  rw [hn,hu]
  linarith
theorem deceleration (u X : ℝ) (hu : 4 ≤ u) (hx : 0 ≤ X) :
    (1-X)/2 ≤ 3*(1-X)/2+X*u/4-1 := by nlinarith
theorem ffs (t y j k i : ℝ) : j-k-j+(t+y-t)*i-(-k)=y*i := by ring
def op (x : ℝ) := x*(x-1)^2*(x-2)
theorem euler (x : ℝ) : op x = 2*x*(x-1)*(x-2)+x*(x-1)*(x-2)*(x-3) := by
  unfold op
  ring
theorem roots : op 0=0 ∧ op 1=0 ∧ op 2=0 ∧
    (∀ x : ℝ, op (1+x)=x^2*(x^2-1)) := by
  unfold op
  refine ⟨by ring,by ring,by ring,?_⟩
  intro x
  ring
theorem scale (a h : ℝ) : 2*(a*(h/2))-a*h=0 := by ring
theorem cubic (a h : ℝ) : 2*(-8*a*(h/2)^2)-(-8*a*h^2)=4*a*h^2 := by ring
theorem weight (s : ℝ) (hs : 0<s) : 0 < 1/(1+s/2)^2 - 1/(1+s)^2 := by
  have ha : 0 < 1+s/2 := by linarith
  have hb : 0 < 1+s := by linarith
  rw [sub_pos]
  exact one_div_lt_one_div_of_lt (by positivity) (by nlinarith)
theorem tail (k l : ℝ) (hk : 0<k) (h : k<1) (hl : 0 ≤ l)
    (hb : (1-k^2)*l ≤ k) :
    1-k^2 ≤ 1-k^2+(1-k^2)^2*l/k ∧
    1-k^2+(1-k^2)^2*l/k ≤ 2*(1-k^2) := by
  constructor
  · exact le_add_of_nonneg_right (by positivity)
  · have h1 : 0 ≤ 1-k^2 := by nlinarith
    have h2 : (1-k^2)^2*l/k ≤ 1-k^2 := by
      rw [div_le_iff₀ hk]
      nlinarith [mul_le_mul_of_nonneg_left hb h1]
    linarith
theorem product (x y : ℝ) (hx : 0<x) (hy : 0<y) :
    2*x^2*y/(3*(2*x+y)) > 0 := by positivity
end Projection
#print axioms Projection.tracefree
#print axioms Projection.change
#print axioms Projection.spectator
#print axioms Projection.budget
#print axioms Projection.barrier
#print axioms Projection.deceleration
#print axioms Projection.ffs
#print axioms Projection.euler
#print axioms Projection.roots
#print axioms Projection.scale
#print axioms Projection.cubic
#print axioms Projection.weight
#print axioms Projection.tail
#print axioms Projection.product

-- Jensen gap after clearing strictly positive denominators
theorem splitGap (x y b : ℝ) :
    (x^2*(y+b)+y^2*(x+b))*(x+y+2*b) -
    (x+y)^2*(x+b)*(y+b) = b^2*(x-y)^2 := by ring
theorem monotoneMass (x y b : ℝ) :
    y^2*(x+b)-x^2*(y+b)=(y-x)*(x*y+b*(x+y)) := by ring
theorem varyingPower (u X v : ℝ) (hu : 4 ≤ u) (hx : 0 ≤ X) (hv : 1/2 ≤ v) :
    (1-X)/2 ≤ 3*(1-X)/2+X*v*u/2-1 := by
  have hp : 2 ≤ v*u := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hp hx]
#print axioms splitGap
#print axioms monotoneMass
#print axioms varyingPower
