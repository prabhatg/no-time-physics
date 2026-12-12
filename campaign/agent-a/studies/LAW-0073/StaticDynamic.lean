import Lean

namespace Law0073

theorem matched_inertia_moments (s : Int) :
    3*s - 8*s + 5*s = 0 ∧
    9*(3*s) + 4*(-8*s) + 5*s = 0 ∧
    81*(3*s) + 16*(-8*s) + 5*s = 120*s := by omega

theorem local_link_torque (left right impulse : Int) :
    (left+impulse)+(right-impulse) = left+right := by omega

-- x12 has initial brackets (0, 1, 0) with (p0, p1, x01).
-- The new p0 row has coefficients (2, 1, 2)/3 under the isolated edge update.
theorem adjacent_spectator_bracket_defect :
    (2*0 + 1*1 + 2*0 : Int) = 1 ∧ (2*0 + 1*1 + 2*0 : Int) ≠ 0 := by decide

-- With three unit rotors and springs, the block solution from left impulse
-- has midpoint angular actions (29,5,1)/35, hence right momentum 2/35.
theorem block_midpoint_tail :
    (5*29-5 : Int) = 4*35 ∧ -(29 : Int)+6*5-1 = 0 ∧ -(5 : Int)+5*1 = 0
      ∧ (2*1 : Int) ≠ 0 := by decide

-- Energy in eighth-units for one canonical unit kick-drift-kick.
theorem local_canonical_energy_change :
    (1*1+1*1+4*1 : Int) = 6 ∧
    (1*1+1*1+4*1 : Int) ≠ 4 := by decide

end Law0073
