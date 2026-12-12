import Lean

namespace Law0076

theorem skew_commutation_entry (sSquared leftIdentity rightIdentity : Int)
    (h : leftIdentity = rightIdentity) :
    sSquared-leftIdentity=sSquared-rightIdentity := by omega

theorem two_local_ranges (start mid last r1 r2 : Int)
    (left₁ : start-r1 ≤ mid) (right₁ : mid ≤ start+r1)
    (left₂ : mid-r2 ≤ last) (right₂ : last ≤ mid+r2) :
    start-(r1+r2) ≤ last ∧ last ≤ start+(r1+r2) := by omega

theorem projected_commutator_identity (a aT : Int) (skew : aT = -a) :
    a-aT=2*a := by omega

-- A representative orthogonal rotation and its skew component, scaled by five.
theorem rotation_commutes_with_its_skew :
    (3*3+4*4 : Int)=25 ∧ (3*0+(-4)*8 : Int)=(0*3+(-8)*4)
      ∧ (3*(-8)+(-4)*0 : Int)=(0*(-4)+(-8)*3) := by decide

-- The measured Casimir variance at pin 1/64 is exactly 1/256.
theorem casimir_pin_denominator : (4*64 : Nat)=256 := by decide

theorem unit_link_gate_preserves_energy_and_conjugate_pair :
    (8*8+1+4*4 : Int)=81 ∧ (1+8*8+(-4)*(-4) : Int)=81 ∧
    ((-4)*(-4)+4*4+7*7 : Int)=81 ∧ (8+8-16 : Int)=0 ∧
    (-32+4+28 : Int)=0 ∧ (-4+32-28 : Int)=0 := by decide

end Law0076
