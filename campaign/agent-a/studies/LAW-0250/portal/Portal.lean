import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
namespace Portal
-- One helicity in physical coordinates. The axial interaction only transfers energy.
theorem maxwell (E B e b H μ p J : ℝ)
    (he : e = (μ-p)*B - 2*H*E - J)
    (hb : b = p*E - 2*H*B) :
    E*e+B*b+2*H*(E^2+B^2)+E*J=μ*E*B := by
  rw [he,hb]
  ring
theorem local_power (E B W : ℝ) (h : E^2+B^2 ≤ 2*W) : E*B ≤ W := by
  nlinarith [sq_nonneg (E-B)]
theorem passive (E B e H μ p J : ℝ)
    (he : e = (μ-p)*B - 2*H*E - J)
    (hp : 0 ≤ p*B) (hh : 0 ≤ H*E) : e+J ≤ μ*B := by linarith
-- δ cut and seed fraction. w is the actual accumulated work up to first hit.
theorem early (W w delayed seed : ℝ) (hw : w+seed = W) (hW : 0<W)
    (hs : seed ≤ W/10^10) (hd : delayed ≤ W/10000) :
    9998/10000*W < w-delayed := by linarith
-- Integrated lower bound on the response over a common post-production interval.
theorem memory (v d r : ℝ)
    (hr : (1+v*d)*r ≥ d) (I : ℝ) (hi : 0 ≤ I) :
    d*I ≤ (1+v*d)*(r*I) := by
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right hr hi
theorem obstruction (I lo hi P L : ℝ) (hI : I ≤ hi)
    (hJ : lo*P ≤ I) (hp : L ≤ P) (hl : 0 ≤ lo)
    (hh : hi < lo*L) : False := by
  linarith [mul_le_mul_of_nonneg_left hp hl]
-- Orthogonal bright/dark mode in a canonical two-vector basis.
theorem perpendicular (a b u v : ℝ) :
    (a*u+b*v)^2+(-b*u+a*v)^2 = (a^2+b^2)*(u^2+v^2) := by ring
theorem null_visible (a b s : ℝ) : a*(-b*s)+b*(a*s)=0 := by ring
theorem stiff_limit (s a b w : ℝ)
    (h : w = a^2+b^2) :
    b*(b*s)-a*(-a*s)=w*s := by rw [h];ring
-- C^2 is the hidden fraction, X = sigma*s/(s^2+p^2).
theorem heat_gap (C X : ℝ) :
    (1-C)*(1+X)*(1+C^2*X) - (1+C)*(1-C^2)*X =
    (1-C)*(1-C*X)^2 := by ring
theorem heat_bound (C X r : ℝ) (h : C ≤ 1)
    (hy : r*((1+X)*(1+C^2*X))=(1-C^2)*X) (hd : 0 < (1+X)*(1+C^2*X)) :
    (1+C)*r ≤ 1-C := by
  have hs := mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (1-C*X))
  rw [← heat_gap C X] at hs
  apply le_of_mul_le_mul_right _ hd
  rw [mul_assoc (1+C), hy]
  linarith
theorem saturation (C X : ℝ) (h : C*X = 1) :
    (1-C)*(1+X)*(1+C^2*X) = (1+C)*(1-C^2)*X := by
  apply sub_eq_zero.mp
  rw [heat_gap,h]
  ring
#print axioms maxwell
#print axioms local_power
#print axioms passive
#print axioms early
#print axioms memory
#print axioms obstruction
#print axioms perpendicular
#print axioms null_visible
#print axioms stiff_limit
#print axioms heat_gap
#print axioms heat_bound
#print axioms saturation
end Portal
