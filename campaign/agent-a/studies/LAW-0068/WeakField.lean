import Lean

namespace WeakField

-- One absorbed oppositely directed pair and one stationary inventory.
theorem pair_conserves (px py pz : Int) :
    (1 + 1 : Int) = 2 ∧ px + (-px) = 0 ∧ py + (-py) = 0 ∧ pz + (-pz) = 0 := by
  omega

def linkFlux (a b : Int) : Int := a - b

theorem opposite_link_flux (a b : Int) :
    linkFlux a b + linkFlux b a = 0 := by
  unfold linkFlux
  omega

-- In signature −+++, a sole time component of the trace-reversed
-- perturbation has trace −s. These are twice the reconstructed components.
theorem static_trace_reversal (s : Int) :
    2 * s - (-1) * (-s) = s ∧ 2 * 0 - 1 * (-s) = s := by
  omega

theorem optical_split (lapse : Int) (signal : lapse ≠ 0) :
    lapse + (-lapse) = 0 ∧ lapse + 0 ≠ 2 * lapse ∧ lapse + lapse = 2 * lapse := by
  omega

theorem lapse_outside_three_percent (lapse : Int) (signal : 0 < lapse) :
    100 * (2 * lapse - lapse) > 3 * (2 * lapse) := by
  omega

theorem matched_primary (phase hazard angle : Int) :
    (phase + phase, hazard + hazard, angle + angle) =
    (2 * phase, 2 * hazard, 2 * angle) := by
  have hp : phase + phase = 2 * phase := by omega
  have hh : hazard + hazard = 2 * hazard := by omega
  have ha : angle + angle = 2 * angle := by omega
  rw [hp, hh, ha]

theorem stable_angle_breaks_bypass (angle : Int) (signal : angle ≠ 0) :
    angle ≠ 2 * angle := by
  omega

theorem witness_co_response_restores_collision (angle : Int) :
    angle + angle = 2 * angle := by
  omega

end WeakField
