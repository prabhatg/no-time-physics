import Lean

namespace Law0071

-- Scaled by three. The two maps differ in the parity of the arm-antisymmetric mode.
def forkKeep (a b c : Int) := (-a + 2*b + 2*c, 2*a + 2*b - c, 2*a - b + 2*c)
def forkFlip (a b c : Int) := (-a + 2*b + 2*c, 2*a - b + 2*c, 2*a + 2*b - c)

theorem same_recoil_different_arms :
    forkKeep 9 3 0 = (-3,24,15) ∧ forkFlip 9 3 0 = (-3,15,24) := by decide

theorem example_budgets :
    (9 + 3 + 0 : Int) = -1 + 8 + 5 ∧
    (9*9 + 3*3 : Int) = (-1)*(-1) + 8*8 + 5*5 ∧
    (9 + 3 + 0 : Int) = -1 + 5 + 8 ∧
    (9*9 + 3*3 : Int) = (-1)*(-1) + 5*5 + 8*8 := by decide

end Law0071
