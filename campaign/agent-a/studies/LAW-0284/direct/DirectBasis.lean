import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Direct

theorem differentClasses (m s : ℕ) (h : m+s=1) : m < 2 ∧ (m=1 → s=0) := by
  omega

theorem split (w p : ℚ) :
    p * (3/2)^2 + (w-p) = w+5*p/4 ∧
    p * (3/2) + (w-p) = w+p/2 := by
  constructor <;> ring

theorem factors :
    (75:ℚ) * (4/75) * 8^2 = 256 ∧
    (936:ℚ) + 5*312/4 = 1326 ∧
    (936:ℚ) + 312/2 = 1092 ∧
    (936:ℚ) * (3/2)^2 = 2106 := by
  norm_num

theorem sameCenter :
    (256:ℚ)*165*(2106+8*1326)/(495*2106) = 41728/81 := by norm_num
theorem separateCenters :
    (256:ℚ)*120*(2*1404+7*1092)/(495*2106) = 274432/891 := by norm_num

#print axioms differentClasses
#print axioms split
#print axioms factors
#print axioms sameCenter
#print axioms separateCenters

end Direct
