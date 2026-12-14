import Lean

namespace Law0071

theorem interaction_conserves_angular (rotor wave impulse : Int) :
    (rotor - impulse) + (wave + impulse) = rotor + wave := by
  omega

theorem matched_inertia_exchanges_ports (rotor wave : Int) :
    rotor - (rotor - wave) = wave ∧ wave + (rotor - wave) = rotor := by
  omega

theorem matched_energy_for_opposite_echo (wave : Int) :
    wave * wave = (-wave) * (-wave) := by rw [Int.neg_mul_neg]

theorem odd_bending_distinguishes_opposite_echo (even orientation : Int) (signal : orientation ≠ 0) :
    (even + orientation) - (even - orientation) ≠
    (even - orientation) - (even + orientation) := by omega

theorem opposite_source_recoil (openMomentum echo : Int) (signal : echo ≠ 0) :
    (openMomentum + echo) - openMomentum = -((openMomentum - echo) - openMomentum) ∧
    openMomentum + echo ≠ openMomentum - echo := by omega

def delivered (signal : Nat → Int) : Nat → Nat → Int
  | 0, mark => signal mark
  | _ + 1, 0 => 0
  | travel + 1, mark + 1 => delivered signal travel mark

theorem nothing_before_travel (signal : Nat → Int) (travel mark : Nat) (bound : mark < travel) :
    delivered signal travel mark = 0 := by
  induction travel generalizing mark with
  | zero => omega
  | succ h ih =>
    cases mark with
    | zero => rfl
    | succ m => exact ih m (by omega)

theorem first_echo_round_trip (signal : Nat → Int) (length : Nat) :
    delivered signal (length + length) (length + length) = signal 0 := by
  have arrival (delay : Nat) : delivered signal delay delay = signal 0 := by
    induction delay with
    | zero => rfl
    | succ h ih => exact ih
  exact arrival (length + length)

end Law0071
