import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Cone
theorem upper (y : ℝ) (hy : 0 ≤ y) :
    y ≤ 1+(y^4-1)/4 := by
  rw [← sub_nonneg]
  have eq : 1+(y^4-1)/4-y = (y-1)^2*(y^2+2*y+3)/4 := by ring
  rw [eq]
  positivity
theorem lower (y : ℝ) (hy : 0 ≤ y) :
    1+(y^4-1)/4-(y^4-1)^2 ≤ y := by
  rw [← sub_nonneg]
  have eq : y-(1+(y^4-1)/4-(y^4-1)^2) =
      (y-1)^2*(1+6*y+11*y^2+16*y^3+12*y^4+8*y^5+4*y^6)/4 := by ring
  rw [eq]
  positivity
theorem ruler (x y : ℝ) (hx : 0 ≤ x) (h : y^4 < x^4) :
    y < x := by
  apply lt_of_not_ge
  intro hxy
  exact (not_le_of_gt h) (pow_le_pow_left₀ hx hxy 4)
end Cone
#print axioms Cone.lower
#print axioms Cone.upper
#print axioms Cone.ruler
