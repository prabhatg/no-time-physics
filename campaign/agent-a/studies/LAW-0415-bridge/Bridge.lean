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

-- Clear denominators before substituting q = (s*k-1)/s.
theorem inverseCost (s k l : ℝ) :
    s^2*l-2*s*k+1 = (s*k-1)^2 + s^2*(l-k^2) := by ring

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

namespace Bridge415
-- a = mean eigenvalue, b = mean reciprocal eigenvalue.
theorem spectralMean (a b L : ℝ) (h : a + L*b ≤ 1 + L)
    (hp : 0 ≤ a + L*b) : 4*L*(a*b-1) ≤ (L-1)^2 := by
  have hh : (a+L*b)^2 ≤ (1+L)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 1+L+(a+L*b) by linarith)]
  nlinarith [sq_nonneg (a-L*b)]

theorem eigenEndpoint (u L : ℝ) (h1 : 1 ≤ u) (h2 : u ≤ L) :
    u^2+L ≤ (1+L)*u := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2)]

theorem couplingFloor (e x : ℝ) (he : 0 ≤ e) (hx : 0 ≤ x)
    (h : 4*(1+x)*e ≤ x^2) :
    2*(e+Real.sqrt (e*(1+e))) ≤ x := by
  have hx2 : 0 ≤ x-2*e := by
    by_contra! hn
    have q := mul_nonpos_of_nonneg_of_nonpos hx (le_of_lt hn)
    nlinarith [mul_nonneg hx he]
  have hs := Real.sq_sqrt (show 0 ≤ e*(1+e) by positivity)
  by_contra! hn
  have t := mul_pos (show 0 < 2*Real.sqrt (e*(1+e))-(x-2*e) by linarith)
    (show 0 < 2*Real.sqrt (e*(1+e))+(x-2*e) by linarith)
  nlinarith
end Bridge415
#print axioms Bridge415.spectralMean
#print axioms Bridge415.eigenEndpoint
#print axioms Bridge415.couplingFloor
