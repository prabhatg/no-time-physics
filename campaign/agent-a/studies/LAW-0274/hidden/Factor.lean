import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Factor

-- Scaled nilpotent direction y=Y/√3. The light block is unchanged in the
-- Schur complement. Here B is the contraction of H_i with the light test vector.
theorem square (t y B L : ℝ) :
    3*y^2 + 2*y*B + B^2/3 + t*L = 3*(y+B/3)^2 + t*L := by ring

-- Scalar is massless relative to its fermion in the F channel if the projected
-- curvature of the stabilizer metric has the specified value.
theorem slope (u a : ℝ) (hu : 0 < u) :
    u*(2/3-a)=0 ↔ a=2/3 := by
  rw [mul_eq_zero]
  constructor
  · intro h
    rcases h with h|h <;> linarith
  · intro h
    exact Or.inr (by linarith)

-- Eliminating the entire spectator F dependence amounts to a pointwise relation.
theorem allBackground (F t Z : ℝ) (hF : 0<F) :
    F=F*t^2*Z ↔ t^2*Z=1 := by
  rw [mul_assoc]
  constructor
  · intro h
    exact mul_left_cancel₀ hF.ne' (by rw [←h, mul_one])
  · intro h
    rw [h,mul_one]

-- Common imaginary mode p versus Im X. g and w are signed.
theorem determinant (a d g w : ℝ) :
    (a+4*w^2)*(2*g^2+d)-8*g^2*w^2 = a*(2*g^2+d)+4*w^2*d := by ring

theorem stable (a d g w : ℝ) (ha : 0<a) (hd : 0≤d) (h : 0<2*g^2+d) :
    0<(a+4*w^2)*(2*g^2+d)-8*g^2*w^2 := by
  rw [determinant]
  exact add_pos_of_pos_of_nonneg (mul_pos ha h) (by positivity)

end Factor
#print axioms Factor.square
#print axioms Factor.slope
#print axioms Factor.allBackground
#print axioms Factor.determinant
#print axioms Factor.stable
