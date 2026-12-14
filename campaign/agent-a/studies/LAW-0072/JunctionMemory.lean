import Lean

namespace Law0072

theorem balanced_hub_port_impulses (sourceHalf left right spring : Int) :
    (sourceHalf + left - spring) + (sourceHalf + right + spring) =
      2*sourceHalf + left + right := by omega

theorem equal_source_obscures_antisymmetry (common odd : Int) :
    (common + odd) + (common - odd) = (common - odd) + (common + odd) := by
  omega

theorem opposite_arm_momentum_same_energy (odd : Int) :
    odd * odd = (-odd) * (-odd) := by rw [Int.neg_mul_neg]

theorem opposite_prestress_distinguishes_reciprocal (even odd : Int) (h : odd ≠ 0) :
    (even + odd) - (even - odd) ≠ (even - odd) - (even + odd) := by omega

-- For the concrete fixture I=1, z=12, K=22, the first differential action is 1.
-- The next differential action is -5/6, despite zero fresh differential input.
theorem critical_null_and_delayed_delivery :
    (2*1 + 2*12 + 22 : Int) * 1 = 2*24 ∧
    (2*12 : Int) * 1 - 24 = 0 ∧
    (2*1 + 2*12 + 22 : Int) * (-5) = 6*2*(2*1-22) ∧
    (2*12 : Int) * (-5) ≠ 0 := by decide

end Law0072
