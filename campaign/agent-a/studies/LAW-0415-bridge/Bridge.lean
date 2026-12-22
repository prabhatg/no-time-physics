import Mathlib
namespace Bridge415

theorem record (f : ℕ → ℕ → ℝ) (a b : ℕ)
    (cp : f a b = - f a b) : f a b = 0 := by linarith

theorem fixedPhase (c s : ℝ) (unit : c^2+s^2=1) (t : s = -s) :
    s=0 ∧ (c=1 ∨ c= -1) := by
  have hs : s=0 := by linarith
  have h : (c-1)*(c+1)=0 := by nlinarith
  refine ⟨hs, ?_⟩
  rcases mul_eq_zero.mp h with h|h
  · left; linarith
  · right; linarith

theorem equalDeficit (x y z t a b : ℝ) (u : a=t*x*z) (v : b=t*y*z) :
    x*b=y*a := by rw [u,v]; ring

theorem area (a b c d e f : ℝ) :
    (a^2+b^2+c^2+d^2+e^2+f^2)^2 -
    4*((a*e-b*d)^2+(b*f-c*e)^2+(c*d-a*f)^2) =
    (a^2+b^2+c^2-(d^2+e^2+f^2))^2 + 4*(a*d+b*e+c*f)^2 := by ring

theorem weighted (a b c x y z : ℝ) :
    (a^2+b^2+c^2)*(x^2+y^2+z^2)-(a*x+b*y+c*z)^2 =
    (a*y-b*x)^2+(b*z-c*y)^2+(c*x-a*z)^2 := by ring

theorem floorBound (i n a d : ℝ) (h : i^2 ≤ d*a) (k : 4*a ≤ n^2)
    (hd : 0 ≤ d) : 4*i^2 ≤ d*n^2 := by
  nlinarith [mul_le_mul_of_nonneg_left k hd]

theorem inverseCost (s k l : ℝ) (hs : s ≠ 0) (h : s*k-1 ≠ 0) :
    (s^2*l-2*s*k+1)/(s*(s*k-1)) =
    k-1/s+(l-k^2)/(k-1/s) := by
  have hn : k-1/s ≠ 0 := by
    intro e
    apply h
    field_simp at e
    nlinarith
  field_simp
  <;> ring

theorem oneEdge (r a b : ℝ) (h : r ≠ 0) :
    r^2+(a^2+b^2)/r^2-2*Real.sqrt (a^2+b^2) =
    (r^2-Real.sqrt (a^2+b^2))^2/r^2 := by
  have h2 := Real.sq_sqrt (show 0 ≤ a^2+b^2 by positivity)
  field_simp
  <;> nlinarith
end Bridge415
#print axioms Bridge415.record
#print axioms Bridge415.fixedPhase
#print axioms Bridge415.equalDeficit
#print axioms Bridge415.area
#print axioms Bridge415.weighted
#print axioms Bridge415.floorBound
#print axioms Bridge415.inverseCost
#print axioms Bridge415.oneEdge
