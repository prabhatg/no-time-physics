import Std

namespace LocalContact

/-- Adding A then B leaves exactly one more shared-pair imprint than B then A.
    The four readings are the conservative parts plus the d-scaled B imprint. -/
theorem elementary_clock_diamond (baseA baseB held imprint : Int) :
    (baseA + (baseB + held + imprint)) - ((baseB + held) + baseA) = imprint := by
  omega

/-- A shared endpoint forecast cannot fit two distinct elementary edge paths. -/
theorem no_shared_endpoint (reading first second : Int)
    (h : first ≠ second) : ¬(reading = first ∧ reading = second) := by
  omega

/-- Least-action first-excess step for a degree-two threshold vertex.
    A site whose count already equals a stable comparison vector's count
    cannot again fire while its neighbors' received fluxes remain smaller. -/
theorem no_first_excess (initial oursLeft oursRight vLeft vRight spent : Int)
    (hl : oursLeft ≤ vLeft) (hr : oursRight ≤ vRight)
    (stable : initial + vLeft + vRight - 2*spent ≤ 1) :
    ¬ 2 ≤ initial + oursLeft + oursRight - 2*spent := by omega

/-- If an intact terminating legal run has no first excess over any other
    terminating run, its odometer is unique site by site. -/
theorem mutual_least_counts {S : Type} (u v : S → Nat)
    (uv : ∀ i, u i ≤ v i) (vu : ∀ i, v i ≤ u i) : u = v := by
  funext i
  exact Nat.le_antisymm (uv i) (vu i)

end LocalContact
