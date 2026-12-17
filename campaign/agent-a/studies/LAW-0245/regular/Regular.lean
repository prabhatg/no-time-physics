import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Regular
-- First-order evolution of the determinant of the radiation solution columns.
theorem wronskian (y dy u du D f : ℝ) :
    u*(-D*dy-y+f)-(-D*du-u)*y = -D*(u*dy-du*y)+u*f := by ring

-- Scaled Sonin derivative. q>0, q'≤0, y'' = -q y.
theorem sonin (y v q w : ℝ) (hw : w ≤ 0) :
    0 ≤ 2*y*v*q^2+2*v*(-q*y)*q-v^2*w := by
  have hx := mul_nonpos_of_nonneg_of_nonpos (sq_nonneg v) hw
  linarith

-- Lower truncation of J after the nonnegative leading factor is removed.
theorem positiveSeries (x : ℝ) (h : x ≤ 25/4) :
    0 ≤ 1-x/5+x^2/90-x^3/3510 := by
  have h1 := mul_nonneg (sq_nonneg x) (sub_nonneg.mpr h)
  nlinarith [sq_nonneg (x-25/4)]

-- x denotes sqrt(5/2). Integral of the four terms from 1 to 5/2.
theorem contribution (x : ℝ) (h : 1581/1000 ≤ x) :
    58/100 ≤ 2*(x-1)-2/25*((5/2:ℝ)^2*x-1)+
    ((5/2:ℝ)^4*x-1)/405-((5/2:ℝ)^6*x-1)/(3510*13/2) := by
  linarith

theorem floor (a b c y z : ℝ) (ha : 84/100 ≤ a)
    (hb : 58/100 ≤ b) (hc : 314/100 ≤ c)
    (hy : y ≤ 51/100) (hz : z ≤ 15/100) :
    8*(8/100) ≤ c*(a*(46/100+b)-y-z) := by
  have hx : 21/100 ≤ a*(46/100+b)-y-z := by nlinarith
  nlinarith

-- Orthogonal component obstructs simultaneous cancellation of displacement and velocity.
theorem projection (u v x y : ℝ) :
    (u*y-v*x)^2 ≤ (u^2+v^2)*(x^2+y^2) := by
  nlinarith [sq_nonneg (u*x+v*y)]

theorem boundary (a b u w : ℝ) :
    u*(b+w)-a=u*b-a+u*w := by ring

theorem pulse (a b u : ℝ) (h : a+u*b=0) (hb : b<0) (ha : 0<a) : 0<u := by
  by_contra hv
  have := mul_nonneg_of_nonpos_of_nonpos (le_of_not_gt hv) hb.le
  linarith

#print axioms wronskian
#print axioms sonin
#print axioms positiveSeries
#print axioms contribution
#print axioms floor
#print axioms projection
#print axioms boundary
#print axioms pulse
end Regular
