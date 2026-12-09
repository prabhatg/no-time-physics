import Std.Tactic

namespace JointRecord
-- These maps reconstruct any paired binary ledger by ordinary counting.
theorem table_unique (issues port recoil both n00 n10 n01 n11 : Int)
    (hN : n00 + n10 + n01 + n11 = issues)
    (hp : n10 + n11 = port) (hr : n01 + n11 = recoil) (hc : n11 = both) :
    n00 = issues - port - recoil + both ∧ n10 = port - both ∧
    n01 = recoil - both ∧ n11 = both := by omega

-- At J=1 the specified echo has 9 recoil units per 40.5 port units,
-- equivalently 9r = 2p when a² = 1/9. This theorem concerns counts
-- scaled to an exact common denominator, not finite observed frequencies.
theorem echo_joint_scaled (scale : Nat) :
    9 * (2 * scale) = 2 * (9 * scale) := by omega

end JointRecord
