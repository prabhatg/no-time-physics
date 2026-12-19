import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Dynamics
variable (h a b c q v p m k x y z g d u r t : ℝ)
theorem kinetic :
    ((v-h*k/2)^2+(v+h*k/2)^2)/2=v^2+h^2*k^2/4 := by ring
theorem time_product :
    (q+h*v-h^2*k/2)^2+(q-h*v-h^2*k/2)^2-2*q^2 =
    h^2*(2*v^2-2*q*k+h^2*k^2/2) := by ring
theorem edge_product : y^2-x^2-2*x*(y-x)=(y-x)^2 := by ring
theorem gradient_alias :
    ((a-q)^2+(b-q)^2)/2-((a-b)/2)^2=(a+b-2*q)^2/4 := by ring
theorem trace (mass : k=m^2*q-d) :
    (2*x+2*q*d)-(2*v^2-2*q*k+h^2*k^2/2) =
      2*(x-(v^2+h^2*k^2/4)+m^2*q^2) := by rw [mass];ring
theorem ricci :
    -u+x+2*m^2*q^2-3*g*2*(x-u+m^2*q^2)=
    m^2*q^2-(1-6*g)*(u-x-m^2*q^2) := by ring
theorem eigen_update :
    (1-h^2*k/2)^2+h^2*(k*(1-h^2*k/4))=1 := by ring
theorem conservation :
    (v*(1-h^2*k/2)-h*k*(1-h^2*k/4)*q)^2+
    k*(1-h^2*k/4)*((1-h^2*k/2)*q+h*v)^2 =
    v^2+k*(1-h^2*k/4)*q^2 := by ring
theorem kinetic_rate (hg : a-b=2*h*p) (he : a+b-2*q= -h^2*k) :
    (a-q)^2-(q-b)^2= -2*h^3*p*k := by
  rw [show (a-q)^2-(q-b)^2=(a-b)*(a+b-2*q) by ring,hg,he]
  ring
theorem flux_split : x*(y-q)+(y-q)*(z-x)/2=(x+z)*(y-q)/2 := by ring
theorem flux_cancel : (x+z)*(y-q)/2+(z+x)*(q-y)/2=0 := by ring
theorem boost_ratio (ha : a ≠ 0) :
    (a*(1+(1-6*g)*u)-a*(-(1-6*g)*u))/
      (a*(1+(1-6*g)*u)+a*(-(1-6*g)*u))=1+2*(1-6*g)*u := by
  rw [show a*(1+(1-6*g)*u)+a*(-(1-6*g)*u)=a by ring]
  field_simp
  ring
theorem unique_gain (hu : 0 < u) (H : 1+2*(1-6*x)*u=1+2*(1-6*y)*u) :
    x=y := by
  have z : (x-y)*u=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (ne_of_gt hu))
theorem scale_degeneracy (hg : g ≠ 0) :
    (x/g)*(g*d)=x*d ∧ (y/g^4)*(g*r)^4=y*r^4 := by
  constructor <;> field_simp <;> ring
theorem residual :
    (x+y)^2-(x^2+y^2)=2*x*y := by ring
theorem opposite_copy : x^3+(-x)^3=0 ∧ x^2+(-x)^2=2*x^2 := by constructor <;> ring
theorem shots (ha : 0 < a) (h : d^3 ≤ v+a^2) :
    25*(d^3/a^2-1) ≤ 25*v/a^2 := by
  rw [div_sub_one (by positivity : a^2 ≠ 0), ← mul_div_assoc]
  exact div_le_div_of_nonneg_right (by linarith) (sq_nonneg a)
theorem dilation : (x+y+m)+(y-x)=2*y+m := by ring
end Dynamics
#print axioms Dynamics.kinetic
#print axioms Dynamics.time_product
#print axioms Dynamics.edge_product
#print axioms Dynamics.gradient_alias
#print axioms Dynamics.trace
#print axioms Dynamics.ricci
#print axioms Dynamics.eigen_update
#print axioms Dynamics.conservation
#print axioms Dynamics.kinetic_rate
#print axioms Dynamics.flux_split
#print axioms Dynamics.flux_cancel
#print axioms Dynamics.boost_ratio
#print axioms Dynamics.unique_gain
#print axioms Dynamics.scale_degeneracy
#print axioms Dynamics.residual
#print axioms Dynamics.opposite_copy
#print axioms Dynamics.shots
#print axioms Dynamics.dilation
