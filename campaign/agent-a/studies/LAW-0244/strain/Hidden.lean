import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Hidden

-- Inertia and static strength under the sign change
theorem inertia (p h r : ℝ) :
    (h*p+r)^2 - (h*p-r)^2 = 4*p*(h*r) := by ring

theorem clamped (p h r H : ℝ) :
    H*(h*p+r-h*p)^2 = H*(h*p-r-h*p)^2 := by ring

-- Elimination of one hidden coordinate
theorem drive (H h x y r z : ℝ) (sol : (H-z)*y=H*(h*x+r)) :
    (H-z)*(H*h*(y-h*x-r)) = z*H*h*(h*x+r) := by
  have step := congrArg (fun a : ℝ => H*h*a) sol
  dsimp at step
  linarith

theorem dark (a b : ℝ) (ha : 0 < a) (hb : b=a) :
    (a-b)^2=0 ∧ 0 < (a+b)^2 := by
  rw [hb]
  constructor
  · ring
  · exact sq_pos_of_pos (add_pos ha ha)

theorem stress (a b : ℝ) :
    (a+b)^2 - (a-b)^2 = 4*a*b := by ring

-- The first mass moment cancels. The remaining sum has two more powers of z.
theorem gapTerm (H z h r : ℝ) (hH : H ≠ z) :
    z * H * h * r / (H-z) = z*h*r + z^2*h*r/(H-z) := by
  have hne := sub_ne_zero.mpr hH
  field_simp
  ring

-- Weighted Cauchy in three dimensions
theorem weighted (a b c x y z : ℝ) :
    (a*x+b*y+c*z)^2 ≤ (a^2+b^2+c^2)*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (a*y-b*x), sq_nonneg (b*z-c*y), sq_nonneg (a*z-c*x)]

theorem bound (H G : ℝ) (h : 1 < G) (hG : G ≤ H) :
    0 < G*(G-1)^2 ∧ G*(G-1)^2 ≤ H*(H-1)^2 := by
  have gp : 0 < G := by linarith
  have u : 0 < G - 1 := by linarith
  have v : (G-1)^2 ≤ (H-1)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hG) (show 0 ≤ H + G - 2 by linarith)]
  exact ⟨mul_pos gp (sq_pos_of_pos u), mul_le_mul hG v (sq_nonneg _) (by linarith)⟩

#print axioms inertia
#print axioms clamped
#print axioms drive
#print axioms dark
#print axioms stress
#print axioms gapTerm
#print axioms weighted
#print axioms bound

end Hidden

namespace Hidden
theorem secondGap (H w : ℝ) (h : 1 < H) (hw : w < 1) :
    1/(H-1) - 1/(H-w) = (1-w)/((H-1)*(H-w)) := by
  have h1 : H - 1 ≠ 0 := by linarith
  have h2 : H - w ≠ 0 := by linarith
  field_simp

theorem safe (x t b : ℝ) (h : t^2 ≤ b) (p : b < x^2) :
    (x+t)^2 > 0 := by
  apply sq_pos_of_ne_zero
  intro f
  have ht : t = -x := by linarith
  rw [ht] at h
  nlinarith
#print axioms secondGap
#print axioms safe
end Hidden
