import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Light
variable (r x y z h a b c d w m p q j t g : ℝ)

-- Four entries of the improvement, multiplied by radius where appropriate.
theorem energy_ward :
    -(r*x+2*y)+r*x+2*y=0 := by ring
theorem momentum_ward (hr : r ≠ 0) :
    r*t + r*(-t+2*y/r-2*x/r^2) +
      2*((-w+2*x/r)-(-w+y+x/r))=0 := by
  field_simp
  ring
theorem improvement_mass :
    -(2*r*x+r^2*y)=r*(-r*y-2*x) := by ring
theorem improvement_lapse (hr : r ≠ 0) :
    -r^2*x/r^2+r*(-t+2*x/r)=x-r*t := by
  field_simp
  ring
theorem tidal (hr : r ≠ 0) (ward : j= -q-2*(p-t)/r) :
    x-2*m/r^3+p+r*q+r*j=x-p+2*t-2*m/r^3 := by
  rw [ward]
  field_simp
  ring
theorem improvement_tidal (hr : r ≠ 0) :
    (-y-2*x/r)-(-z+2*x/r)+2*(-z+y+x/r)-2*(-r^2*x)/r^3=y-z := by
  field_simp
  ring

-- c=cos(w(b-r)), d=sin(w(b-r))/w. Product derivative with respect to r.
theorem ray_primitive :
    -r*y*c - (y+r*w^2*x)*d =
    -((c+r*w^2*d-c)*x+(r*c+d)*y) := by ring
theorem zero_boundary (ha : x=0) (hb : y=0) :
    (a*c+d)*x-b*y=0 := by rw [ha,hb];ring
theorem length_boundary (ha : x=0) (hb : y=0) :
    a*x-b*y+z=z := by rw [ha,hb];ring
theorem null (hh : 0 < h) : h^2*x ≤ 0 ↔ x ≤ 0 := by
  constructor
  · intro u
    by_contra! v
    exact (not_lt_of_ge u) (by positivity)
  · intro u
    exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg h) u
theorem alias_scale (hh : h ≠ 0) : (x/h^4)*(h*y)^4=x*y^4 := by
  field_simp;ring
theorem c_not_coupling : c*(2*g)^2=4*(c*g^2) := by ring
theorem standard (hx : x>0) (hy : y>0) : x*(2*y) ≠ x*y := by nlinarith
theorem retarded_collection (hr : a ≤ r) (hb : r ≤ b) :
    (r-a)+(r-a) ≤ 2*(b-a) ∧ (2*b-r-a)+(r-a)=2*(b-a) ∧ 0 ≤ r-a := by
  constructor
  · linarith
  constructor <;> linarith
theorem growth (hh : h ≠ 0) : (x/(h^2))^2=x^2/h^4 := by
  field_simp;left;ring

noncomputable def differences (f : ℕ → ℝ) (i : ℕ) := f (i+1)-f i

theorem cancellation (f : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, differences f i)=f n-f 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih]
    unfold differences
    ring

theorem endpoint (f : ℕ → ℝ) (n : ℕ) (u : f 0=0) (v : f n=0) :
    (∑ i ∈ Finset.range n, differences f i)=0 := by
  rw [cancellation,u,v,sub_zero]

theorem source_variance :
    w*x^2+(1-w)*y^2-(w*x+(1-w)*y)^2=w*(1-w)*(x-y)^2 := by ring

theorem uniform_pressure :
    (1+x)*(1+3*x)-(1+4*x)=3*x^2 := by ring
end Light
#print axioms Light.energy_ward
#print axioms Light.momentum_ward
#print axioms Light.improvement_mass
#print axioms Light.improvement_lapse
#print axioms Light.tidal
#print axioms Light.improvement_tidal
#print axioms Light.ray_primitive
#print axioms Light.zero_boundary
#print axioms Light.length_boundary
#print axioms Light.null
#print axioms Light.alias_scale
#print axioms Light.c_not_coupling
#print axioms Light.standard
#print axioms Light.retarded_collection
#print axioms Light.growth
#print axioms Light.cancellation
#print axioms Light.endpoint
#print axioms Light.source_variance
#print axioms Light.uniform_pressure
