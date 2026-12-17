import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Eta

theorem period (a m N : ℝ) :
    -N*(1-2*(a-m))+2*N*m = N*(2*a-1) := by ring

theorem anomaly (e B L U : ℝ) :
    2*(e*B*L)*(e*U) = 2*e^2*B*U*L := by ring

theorem crossing (n h : ℝ) :
    -n*(1-2*h)+2*n - (-n*(1-2*(1+h))) = 0 := by ring

theorem radial (r c : ℝ) (hc : 0 ≤ c) (hb : c ≤ 5/4) :
    1+(r+c)/3+(r^2+c^2)/4 ≤ 2+r/3+r^2/4 := by
  nlinarith

theorem gradient (r : ℝ) :
    2*(r/2 + r/2*(1+r/3+r^2/4)) = r*(2+r/3+r^2/4) := by ring

theorem expansion (r : ℝ) :
    r*(2+r/3+r^2/4)^2 =
    4*r+4*r^2/3+10*r^3/9+r^4/6+r^5/16 := by ring

theorem cover (a b c d e : ℝ)
    (h : a ≤ 3) (k : b ≤ 6/2) (p : c ≤ 19/4)
    (q : d ≤ 60/8) (m : e ≤ 225/16) :
    4*a+4*b/3+10*c/9+d/6+e/16 < 24 := by linarith

theorem total (eta N high : ℝ) (h : |eta| ≤ 2) (k : N ≤ 1) (p : high ≤ 1) :
    |eta| + 2*N + high ≤ 5 := by linarith

theorem first (z L d : ℝ) (hz : 0 < z) (hl : 0 ≤ L)
    (hd : 0 ≤ d) (k : L ≤ 2*z) (h : z^4 ≤ d*5*L^3) : z ≤ 40*d := by
  have h1 : 0 ≤ (2*z-L)*(4*z^2+2*z*L+L^2) :=
    mul_nonneg (by linarith) (by positivity)
  have h2 : 0 ≤ d*((2*z-L)*(4*z^2+2*z*L+L^2)) := mul_nonneg hd h1
  by_contra hf
  have hp : 0 < z-40*d := sub_pos.mpr (lt_of_not_ge hf)
  have hh : 0 < (z-40*d)*z^3 := by positivity
  linarith
end Eta
#print axioms Eta.period
#print axioms Eta.anomaly
#print axioms Eta.crossing
#print axioms Eta.radial
#print axioms Eta.gradient
#print axioms Eta.expansion
#print axioms Eta.cover
#print axioms Eta.total
#print axioms Eta.first
