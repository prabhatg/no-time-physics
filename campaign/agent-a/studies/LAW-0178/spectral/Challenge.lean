import Std

namespace Spectral

variable {X Y : Type}

def steps (U : X → X) : Nat → X → X
  | 0, x => x
  | n+1, x => U (steps U n x)

theorem reverseIntertwines (E F : X → X) (h : ∀ x, E (E x) = x) (x : X) :
    E ((E ∘ F) x) = (F ∘ E) (E x) := by
  simp [Function.comp_def, h]

theorem moveThrough (E U V : X → X) (h : ∀ x, E (U x) = V (E x))
    (n : Nat) (x : X) : E (steps U n x) = steps V n (E x) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [steps, h, ih]

theorem reverseReading (E F : X → X) (h : ∀ x, E (E x) = x)
    (x : X) (hx : E x = x) (readout : X → Y)
    (hr : ∀ z, readout (E z) = readout z) (n : Nat) :
    readout (steps (E ∘ F) n x) = readout (steps (F ∘ E) n x) := by
  have p := moveThrough E (E ∘ F) (F ∘ E) (reverseIntertwines E F h) n x
  rw [hx] at p
  rw [← p, hr]

theorem phaseBounds (q2 scale : Int) (lo : 0 < q2) (hi : q2 ≤ 12 * scale) :
    -8 * scale < 8 * scale - q2 ∧ 8 * scale - q2 < 8 * scale := by
  omega

theorem subtractSigns (x s : Int) (h : x = s) (h' : x = -s) : s = 0 := by
  omega

end Spectral
#print axioms Spectral.reverseIntertwines
#print axioms Spectral.moveThrough
#print axioms Spectral.reverseReading
#print axioms Spectral.phaseBounds
#print axioms Spectral.subtractSigns
