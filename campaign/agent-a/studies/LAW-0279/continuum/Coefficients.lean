import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
namespace Induced
theorem traces (R F : ℝ) :
    4*(R/6 - R/4) = -R/3 ∧ 2*F/2 - 4*F/12 = 2*F/3 := by
  constructor <;> ring
theorem inverse (N J I p : ℝ) (hp : p ≠ 0) :
    -N*J/(32*p^2*3)= -(N*J/(6*p))/(16*p) ∧
    2*N*I/(3*32*p^2)=(N*I/(12*p^2))/4 := by
  constructor
  · field_simp
    ring_nf
    simp
  · field_simp
    ring
theorem strip (N p A u y c g : ℝ) (hp : p ≠ 0)
    (hY : y = c-u) (hA : 3*p*A=N*(u-g)) :
    A=N*(c-y-g)/(3*p) := by
  rw [hY]
  field_simp
  nlinarith
theorem dilation (m L G r : ℝ) (hr : r ≠ 0) :
    (m/r)^2*(r*L)^2=m^2*L^2 ∧ (r^2*G)*(m/r)^2=G*m^2 := by
  constructor <;> field_simp <;> ring
end Induced
#print axioms Induced.traces
#print axioms Induced.inverse
#print axioms Induced.strip
#print axioms Induced.dilation
