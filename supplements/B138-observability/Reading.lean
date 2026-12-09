import Std

namespace MaterialRecord

/-- A deterministic reading factors through a detector exactly when every
    preparation giving the same record has the same required reading. -/
theorem factors_through_record {X R Y : Type} [Inhabited Y]
    (record : X → R) (reading : X → Y) :
    (∃ forecast : R → Y, ∀ x, forecast (record x) = reading x) ↔
    (∀ x y, record x = record y → reading x = reading y) := by
  classical
  constructor
  · rintro ⟨f, hf⟩ x y h
    rw [← hf x, ← hf y, h]
  · intro single
    let f := fun r => if h : ∃ x, record x = r then reading (Classical.choose h) else default
    refine ⟨f, ?_⟩
    intro x
    have exists_pre : ∃ y, record y = record x := ⟨x, rfl⟩
    simpa only [f, dif_pos exists_pre] using
      (single (Classical.choose exists_pre) x (Classical.choose_spec exists_pre))

/-- For a finite-resolution instrument the two allowed closed bands must overlap
    if the same forecast is to meet both tolerances. Units are integer bins. -/
theorem incompatible_bands (lo hi p tolerance : Int)
    (split : hi - lo > 2 * tolerance) :
    ¬ (p - lo ≤ tolerance ∧ hi - p ≤ tolerance) := by omega

end MaterialRecord
