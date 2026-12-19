import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

import Mathlib.Tactic.Positivity
import Mathlib.Data.List.Basic
namespace Physics
variable (x y z t k c d a b r g h p q m u v w : ℝ)
theorem meanWeight :
    1+6/5*(c^2+h^2/6)+9/25*(c^4+c^2*h^2+h^4/15) =
    1+6/5*(h^2/6)+9/25*(h^4/15)+c^2*(6/5+9/25*(c^2+h^2)) := by ring
theorem expectedRatio (ha : 0<a) (hr : 0<r) (hy : 0<y) :
    (r*a*x)/(r*a*y)=x/y := by field_simp; ring
theorem poissonContrast (ha : 0<a) (hr : 0<r) (hxy : y<x) :
    r*a*y<r*a*x := mul_lt_mul_of_pos_left hxy (by positivity)
theorem weyl2 (hk : 0<k) : k^2*(a/k^2)=a := mul_div_cancel₀ a (by positivity)
theorem gauge4 (hk : 0<k) (hg : 0<g) : k^4*(1/k^2)^2/g = 1/g := by
  field_simp
  left; ring
theorem dimensionless (hk : 0<k) (hg : 0<g) (he : 1/(k*g)=1/g) : k=1 := by
  field_simp at he
  nlinarith
theorem scalarWork (e f : ℝ) :
    e*(-a*x-b*y)+x*(a*e)+y*(b*e)+f-f=0 := by ring
theorem conservedSource (j : ℝ)
    (hm : a = j*v) (hf : b = -j*v) : a+b=0 := by linarith
theorem acceleration (m2 : ℝ) (hm : 0<m2) (hb : 0<b) (hp : p ≠ 0) :
    x-b*m2*p^2<x := by have : 0<p^2 := sq_pos_of_ne_zero hp; simp [show 0<b*m2*p^2 by positivity]
theorem radiation (e b : ℝ) :
    -((e^2+b^2)/2)+(e^2+b^2)/2+(e^2-b^2)/2+(b^2-e^2)/2=0 := by ring
theorem pressure (e f : ℝ) : 2*(e*(1-f)-(1-e)*f)=(2*e-1)+(1-2*f) := by ring
theorem nullSupport : (x-y)+(-x+y)=0 := by ring
theorem eotvos (he : 2+c*(a+b)≠0) :
    2*((1+c*a)-(1+c*b))/((1+c*a)+(1+c*b)) = c*(a-b)/(1+c*(a+b)/2) := by
  have h1 : (1+c*a)+(1+c*b)≠0 := by intro h; apply he; linarith
  have h2 : 1+c*(a+b)/2≠0 := by intro h; apply he; linarith
  field_simp
  ring
theorem eta_limit (hk : 0<k-m*u) (hm : 0≤m) (hd : 0≤d) :
    k*d/(1+m*d)≤u ↔ d≤u/(k-m*u) := by
  rw [div_le_iff₀ (by positivity),le_div_iff₀ hk]
  constructor <;> intro h <;> nlinarith
theorem cassini (hd : 0≤d) :
    (1 + (1-2*d/(1+d)))/2=1/(1+d) := by
  field_simp
  ring
theorem nullFlow (hk : 0<k) (hx : -1<x) (hy : x<1) :
    let y := ((1+x)*k-(1-x))/((1+x)*k+(1-x));
    -1 < y ∧ y < 1 := by
  have h1 : 0<(1+x)*k := mul_pos (by linarith) hk
  have h2 : 0<(1+x)*k+(1-x) := by linarith
  dsimp
  rw [lt_div_iff₀ h2, div_lt_iff₀ h2]
  constructor <;> linarith
theorem fixedEdge (hk : 0<k) :
    ((1+(1:ℝ))*k-(1-1))/((1+1)*k+(1-1))=1 ∧
    ((1+(-1:ℝ))*k-(1-(-1)))/((1+(-1))*k+(1-(-1)))= -1 := by
  constructor <;> field_simp
end Physics
#print axioms Physics.meanWeight
#print axioms Physics.expectedRatio
#print axioms Physics.poissonContrast
#print axioms Physics.weyl2
#print axioms Physics.gauge4
#print axioms Physics.dimensionless
#print axioms Physics.scalarWork
#print axioms Physics.conservedSource
#print axioms Physics.acceleration
#print axioms Physics.radiation
#print axioms Physics.pressure
#print axioms Physics.nullSupport
#print axioms Physics.eotvos
#print axioms Physics.eta_limit
#print axioms Physics.cassini
#print axioms Physics.nullFlow
#print axioms Physics.fixedEdge
