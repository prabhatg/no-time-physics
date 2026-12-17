import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Axis
noncomputable def potential (z w b c : ℝ) := z+b*(z^2+w^2)/2+c*(z^2+w^2)^2/4
theorem parity (z w b c : ℝ) : potential z (-w) b c=potential z w b c := by
  unfold potential
  ring
theorem radial (z b c : ℝ) : potential z 0 b c=z+b*z^2/2+c*z^4/4 := by
  unfold potential
  ring
theorem transverse (z w b c : ℝ) :
    potential z w b c-potential z 0 b c=(b+c*z^2)*w^2/2+c*w^4/4 := by
  unfold potential
  ring
theorem tangent (z w b c : ℝ) :
    potential (z+w) 0 b c-potential z 0 b c=
      (1+b*z+c*z^3)*w+(b+3*c*z^2)*w^2/2+c*z*w^3+c*w^4/4 := by
  unfold potential
  ring
theorem squareExpansion (f r : ℝ) : (f+r)^2-f^2=2*f*r+r^2 := by ring
theorem noSource (l : ℝ) (p : l= -l) : l=0 := by linarith
theorem angularFlat (r x y u v : ℝ) (hu : u=x^2) (hv : v=y^2)
    (h : r*x=0) (k : r*y=0) : r^2*(u+v)=0 := by
  rw [hu,hv]
  linear_combination (r*x)*h+(r*y)*k
theorem angularRead (a b c d j : ℝ) (s : b=1-a-3*c)
    (h : a=3*d-3*c) : b*j=(1-3*d)*j := by
  have hb : b=1-3*d := by linarith
  rw [hb]
theorem bound (P S r : ℝ) : S<r*(P+S) ↔ (1-r)*S<r*P := by
  constructor <;> intro h <;> linarith
theorem coldResponse (r t v : ℝ) : (r*t*v)^2=r^2*t^2*v^2 := by ring
theorem axial (z d : ℝ) : (z*d)*z^2=z^3*d := by ring
theorem angularTorque (z w u : ℝ) : z*(u*w)-w*(1+u*z)= -w := by ring
#print axioms parity
#print axioms radial
#print axioms transverse
#print axioms tangent
#print axioms squareExpansion
#print axioms noSource
#print axioms angularFlat
#print axioms angularRead
#print axioms bound
#print axioms coldResponse
#print axioms axial
#print axioms angularTorque
end Axis
