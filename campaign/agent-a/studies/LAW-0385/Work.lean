import Mathlib

noncomputable section
namespace L385

def lens (d : ℝ) := 1 - 3*d/4 + d^3/16

theorem lens_factor (x y : ℝ) :
    lens x - lens y = (y-x)*(12-x^2-x*y-y^2)/16 := by unfold lens; ring

theorem lens_decreasing (x y : ℝ) (hx : 0 ≤ x) (h : x < y) (hy : y ≤ 2) :
    lens y < lens x := by
  have a : x^2 < 4 := by nlinarith
  have b : y^2 ≤ 4 := by nlinarith
  have c : x*y ≤ 4 := by nlinarith
  apply sub_pos.mp
  rw [lens_factor]
  exact div_pos (mul_pos (by linarith) (by linarith)) (by norm_num)

theorem lens_unique (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ax : x ≤ 2) (ay : y ≤ 2) (h : lens x = lens y) : x = y := by
  rcases lt_trichotomy x y with a | a | a
  · exact False.elim ((lens_decreasing x y hx a ay).ne h.symm)
  · exact a
  · exact False.elim ((lens_decreasing y x hy a ax).ne h)

theorem lens_shift (r d : ℝ) (hr : r ≠ 0) :
    16*r^3*lens (d/r) = (4*r+d)*(2*r-d)^2 := by
  unfold lens
  field_simp
  <;> ring

theorem clock_gap (a b u k : ℝ) : k*(b-u)-k*(a-u)=k*(b-a) := by ring

theorem clock_ratio (a b c u k : ℝ) (hk : k ≠ 0) :
    (k*(b-u)-k*(a-u))/(k*(c-u)-k*(a-u))=(b-a)/(c-a) := by
  rw [clock_gap,clock_gap,mul_div_mul_left _ _ hk]

theorem cubert_control (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    |x-y| *y^2 ≤ |x^3-y^3| := by
  rw [show x^3-y^3=(x-y)*(x^2+x*y+y^2) by ring, abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  exact le_trans (by nlinarith : y^2 ≤ x^2+x*y+y^2) (le_abs_self _)

theorem central_moment (t m w : ℝ) :
    (t-w)^3 = (t-m)^3 - 3*(t-m)^2*(w-m)+3*(t-m)*(w-m)^2-(w-m)^3 := by ring

theorem spatial_scale (d r k : ℝ) (hk : k ≠ 0) :
    lens ((k*d)/(k*r)) = lens (d/r) := by rw [mul_div_mul_left _ _ hk]

theorem density_copy (a r l : ℝ) (hl : l ≠ 0) :
    (r/l^4)*(l*a)^4=r*a^4 := by field_simp <;> ring

theorem finite_copy (s : Finset ℕ) (a r l : ℕ → ℝ) (h : ∀ i ∈ s, l i ≠ 0) :
    ∑ i ∈ s, r i / (l i)^4 * (l i*a i)^4 = ∑ i ∈ s, r i * (a i)^4 := by
  exact Finset.sum_congr rfl (fun i hi => density_copy _ _ _ (h i hi))

theorem one_standard (a b l m f g : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hf : f ≠ 0) (hg : g ≠ 0) :
    (f*a)*(g*m*b) = (f*b)*(g*l*a) ↔ m = l := by
  rw [show f*a*(g*m*b)=f*g*a*b*m by ring, show f*b*(g*l*a)=f*g*a*b*l by ring]
  constructor
  · exact mul_left_cancel₀ (mul_ne_zero (mul_ne_zero (mul_ne_zero hf hg) ha) hb)
  · intro e; rw [e]

theorem drift (f a b : ℝ) (h : b ≠ 0) : f/b*(b*a)=f*a := by field_simp <;> ring

theorem window (z : ℝ) :
    (2*z)^3 - z^3 = 7*z^3 ∧ (3*z)^3-(2*z)^3 = 19*z^3 ∧
    (4*z)^3-(3*z)^3 = 37*z^3 := by refine ⟨?_, ?_, ?_⟩ <;> ring

theorem thin (w h r : ℝ) :
    (1-h)*w + h*(w+r) = w+h*r := by ring

theorem determinant (r s t u x y : ℝ) :
    (r*x+s*y)*u-(t*x+u*y)*s=(r*u-t*s)*x := by ring

theorem cross_sign (a b c d e f : ℝ) :
    (a*c+b*d)*(a*e+b*f)+(a*d-b*c)*(a*f-b*e) =
    (a^2+b^2)*(c*e+d*f) := by ring

theorem no_exclusion (x : ℝ) (h : 3495/10000 ≤ x) : (1:ℝ)/3 < x := by linarith

end L385
#print axioms L385.lens_factor
#print axioms L385.lens_decreasing
#print axioms L385.lens_unique
#print axioms L385.lens_shift
#print axioms L385.clock_gap
#print axioms L385.clock_ratio
#print axioms L385.cubert_control
#print axioms L385.central_moment
#print axioms L385.spatial_scale
#print axioms L385.density_copy
#print axioms L385.finite_copy
#print axioms L385.one_standard
#print axioms L385.drift
#print axioms L385.window
#print axioms L385.thin
#print axioms L385.determinant
#print axioms L385.cross_sign
#print axioms L385.no_exclusion
