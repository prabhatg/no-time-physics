import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Chord

theorem mixed_power (n v : ℕ) (h : 4*v + 2*2 + 4 = 8*n) :
    v + 2 = 2*n := by omega

theorem common_lift (u v b : ℕ) (hu : u ≤ 1) (hv : v ≤ 1)
    (degree : u + v + 2*b = 4) : u = v := by omega

theorem center_capacity (b : ℕ) (h : 6 + 2*b ≤ 8) : b ≤ 1 := by omega

theorem mixed_weight (r : ℚ) :
    (2^2 * 4^2 * (3 / 2) * (1 / 2)) / (120 * 30) * r = r / 75 := by ring

-- Each new edge gives a Haar 1/2, each new ordinary vertex two colors.
theorem singles_path (l : ℕ) (r : ℚ) :
    2^l * ((1 / 2 : ℚ)^l * r) = r := by
  rw [← mul_assoc, ← mul_pow, show (2 : ℚ) * (1 / 2) = 1 by ring, one_pow, one_mul]

def alternate : ℕ → ℤ → ℤ
| 0, d => d
| l+1, d => -alternate l d

theorem doubles_path (l : ℕ) (d : ℤ) :
    alternate (l+2) d = alternate l d := by
  simp [alternate]

theorem cubic (r : ℤ) :
    12 * (-4 * r) = 8 * (-6 * r) ∧
    12 * (-6 * r) = 8 * (-9 * r) ∧
    12^2 * (-4 * r) = 8^2 * (-9 * r) := by
  constructor
  · ring
  · constructor <;> ring

#print axioms mixed_power
#print axioms common_lift
#print axioms center_capacity
#print axioms mixed_weight
#print axioms singles_path
#print axioms doubles_path
#print axioms cubic

end Chord
