import Lean

namespace Law0070

theorem emit_preserves_inventory (rotorA rotorB transfer : Int) :
    (rotorA - transfer) + rotorB + transfer = rotorA + rotorB := by
  omega

theorem capture_preserves_inventory (rotorA rotorB transfer : Int) :
    rotorA + (rotorB + transfer) = rotorA + rotorB + transfer := by
  omega

theorem mirrored_torque (tangent : Int) :
    tangent + (-tangent) = 0 ∧ tangent - (-tangent) = 2 * tangent := by
  omega

theorem different_routes_same_endpoint (rotorA rotorB transfer : Int) :
    (rotorA - transfer, rotorB + transfer) =
    (rotorA + (-transfer), rotorB - (-transfer)) := by
  have a : rotorA - transfer = rotorA + (-transfer) := by omega
  have b : rotorB + transfer = rotorB - (-transfer) := by omega
  rw [a, b]

-- Normalized left eigenrow of the 9-scaled boost for local null response.
theorem unique_covariant_coefficients (α β : Int)
    (energyEq : 25 - 20 * α + 16 * β = 81)
    (stressEq : 16 - 20 * α + 25 * β = 81 * β) :
    α = -2 ∧ β = 1 := by
  omega

theorem momentum_coefficient_check :
    (-40 : Int) + 41 * (-2) - 40 * 1 = 81 * (-2) := by decide

theorem reciprocal_response (common current : Int) :
    (common + current) - (common - current) = 2 * current := by
  omega

def delivered (source : Nat → Int) : Nat → Nat → Int
  | 0, mark => source mark
  | _ + 1, 0 => 0
  | hops + 1, mark + 1 => delivered source hops mark

theorem no_early_signal (source : Nat → Int) (hops mark : Nat) (later : mark < hops) :
    delivered source hops mark = 0 := by
  induction hops generalizing mark with
  | zero => omega
  | succ h ih =>
    cases mark with
    | zero => rfl
    | succ m => exact ih m (by omega)

theorem first_delivery (source : Nat → Int) (hops : Nat) :
    delivered source hops hops = source 0 := by
  induction hops with
  | zero => rfl
  | succ h ih => exact ih

end Law0070
