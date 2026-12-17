import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Nuclear

theorem boundWeight (p b e : ℝ) (hp : 0 ≤ p) (hb : 0 < b) (he : b ≤ e) :
    p*b^2 ≤ p*e^2 := by
  exact mul_le_mul_of_nonneg_left (by nlinarith) hp

theorem positiveShape (x a : ℝ) (hx : 0 < x) (ha : 25*a^2 ≤ 16) :
    0 < x*(1+a) := by
  exact mul_pos hx (by nlinarith [sq_nonneg (a+1)])

theorem binding (m b β : ℝ) : β*m-β*b=β*(m-b) := by ring

theorem universal (β s : ℝ) : 2*s*β*(β-β)=0 := by ring

theorem omitted (f g h β s : ℝ) :
    2*s*(β*(1+h))*(β*(1+f)-β*(1+g))=2*s*β^2*(1+h)*(f-g) := by ring

#print axioms boundWeight
#print axioms positiveShape
#print axioms binding
#print axioms universal
#print axioms omitted

end Nuclear
