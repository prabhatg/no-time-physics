import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace ConeFrame
-- z = step times one spectral value of the whitened deficit.
theorem curvature (w z : ℝ) (h : 0 < 1-z) (g : 0 < 1-2*z) :
    w/(1-2*z)-2*(w/(1-z))+w = 2*w*z^2/((1-2*z)*(1-z)) := by
  field_simp
  ring

theorem positive (w z : ℝ) (hw : 0 < w) (hz : z ≠ 0)
    (h : 0 < 1-z) (g : 0 < 1-2*z) :
    0 < w/(1-2*z)-2*(w/(1-z))+w := by
  rw [curvature w z h g]
  exact div_pos (mul_pos (by linarith) (sq_pos_of_ne_zero hz)) (mul_pos g h)

theorem endpoint (w z : ℝ) (hw : 0 ≤ w) (h : 0 < 1-z) :
    w*z ≤ w/(1-z)-w := by
  rw [le_sub_iff_add_le, le_div_iff₀ h]
  nlinarith [mul_nonneg hw (sq_nonneg z)]

-- Two-column estimate after using the positive spectral decomposition.
theorem frame (s a b t e f g x : ℝ) (hs : 0 < s) (hx : 0 < x)
    (h : s*t ≤ a+b) (ha : x*a ≤ e*f) (hb : x*b ≤ e*g) :
    t ≤ e*(f+g)/(x*s) := by
  apply (le_div_iff₀ (mul_pos hx hs)).mpr
  linarith [mul_le_mul_of_nonneg_left h hx.le]

-- Sherman Morrison identity after writing the unknown excess as r.
theorem rankOne (A B C r t : ℝ)
    (h : r*(A-t*B) = t*C) (hp : 0 < A-t*B) :
    r = t*C/(A-t*B) := by
  exact (eq_div_iff hp.ne').mpr h

theorem rankOrder (A B C u t : ℝ)
    (ha : 0 < A) (hc : 0 ≤ C) (hu : u ≤ t)
    (p : 0 < A-u*B) (q : 0 < A-t*B) :
    u*C/(A-u*B) ≤ t*C/(A-t*B) := by
  rw [div_le_div_iff₀ p q]
  linarith [mul_le_mul_of_nonneg_right hu (mul_nonneg ha.le hc)]

theorem perpendicular (x y a b t : ℝ) (h : x*a+y*b = 0) :
    t*x^2*a+t*x*y*b=0 ∧ t*x*y*a+t*y^2*b=0 := by
  constructor
  · linarith [congrArg (fun z => t*x*z) h]
  · linarith [congrArg (fun z => t*y*z) h]

theorem gain (a b : ℝ) (hb : b ≠ 0) :
    (a/b)*b=a := by field_simp
#print axioms curvature
#print axioms positive
#print axioms endpoint
#print axioms frame
#print axioms rankOne
#print axioms rankOrder
#print axioms perpendicular
#print axioms gain
end ConeFrame
