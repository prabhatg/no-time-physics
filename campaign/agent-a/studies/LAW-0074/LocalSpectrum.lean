import Lean

namespace Law0074

-- Equal nonzero leading terms would need equal degrees.
theorem even_odd_degrees_cannot_cancel (a b : Nat) :
    2*a ≠ 2*b+1 := by omega

theorem one_link_event (position steps next : Nat)
    (reachable : position ≤ steps) (oneLink : next ≤ position+1) : next ≤ steps+1 := by omega

theorem fixed_radius_cannot_reach (distance radius : Nat) (outside : radius < distance) :
    ¬ distance ≤ radius := by omega

theorem three_rotor_midpoint_far_tail :
    (17*305-17 : Int)=16*323 ∧ -(305 : Int)+18*17-1=0 ∧ -(17 : Int)+17*1=0
      ∧ (2 : Int)≠0 := by decide

theorem standing_static_torque_balance (left right : Int) (same : left=right) :
    left-right=0 := by omega

end Law0074
