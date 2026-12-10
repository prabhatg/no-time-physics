import Std

-- Endpoint energy identity after clearing denominators.
-- eStrong and eWeak represent positive magnitudes in a common integer unit.
theorem differenceOfSquares (a b : Int) :
    (a - b) * (a + b) = a * a - b * b := by
  simp only [Int.sub_mul, Int.mul_add]
  rw [Int.mul_comm b a]
  omega

theorem tagSecant (s w h : Int) (spectra : s * s - w * w = h) :
    (s - w) * (s + w) = h := by
  rw [differenceOfSquares]
  exact spectra
