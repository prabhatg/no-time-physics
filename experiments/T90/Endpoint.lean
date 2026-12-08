-- The only algebra required at either endpoint is absorption by zero and 1−1=0.
import Std
namespace B26
variable {R : Type} [Mul R] [Sub R] [OfNat R 0] [OfNat R 1] [OfNat R 2]
def bump (b q t : R) : R := q * b * t * t * (1-t) * (1-t)
def slope (b q t : R) : R := 2 * q * b * t * (1-t) * (1-2*t)
theorem endpoint_zero (b q : R) (hm : ∀ x : R, x * 0 = 0)
    (hz : ∀ x : R, 0 * x = 0) : bump b q 0 = 0 ∧ slope b q 0 = 0 := by
  simp [bump, slope, hm, hz]
theorem endpoint_one (b q : R) (hm : ∀ x : R, x * 0 = 0)
    (hz : ∀ x : R, 0 * x = 0) (hs : (1:R)-1=0) :
    bump b q 1 = 0 ∧ slope b q 1 = 0 := by
  simp [bump, slope, hm, hz, hs]
end B26
