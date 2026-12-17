import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Projection
noncomputable def P (a b c : ℝ) := a - 3*b/5 - 2*c/5

theorem one (d u q l e : ℝ) :
    P (41/10+4*d/15+16*u/15+2*q/15+2*l/5+4*e/5)
      (-19/6+2*q+2*l/3) (-7+2*d/3+2*u/3+4*q/3) =
      44/5-8*q/5+4*(u+e)/5 := by unfold P; ring
theorem yuk (t n : ℝ) : P (17*t/10+3*n/10) (3*t/2+n/2) (2*t) = 0 := by
  unfold P; ring
theorem dRow (x z : ℝ) : P (4*x/75+16*z/15) 0 (2*x/15+38*z/3) = -4*z := by
  unfold P; ring
theorem lRow (x y : ℝ) : P (9*x/50+9*y/10) (3*x/10+49*y/6) 0 = -4*y := by
  unfold P; ring
theorem spread (x y z h : ℝ) (a : y-x ≤ h) (b : z-x ≤ h) : -h ≤ P x y z := by
  unfold P; linarith
theorem cap (p t k m : ℝ) (hp : p ≤ 37.99) (ht : 31.17 ≤ t) (hk : 1.333 ≤ k)
    (hm : m ≤ p-k*t+3) : m < -0.25 := by nlinarith
theorem exclude (d u q : ℤ) (hd : d ≥ 1) (hu : u ≥ 0) (hq : q ≥ 1) :
    d+u+2*q ≠ 1 := by omega
theorem ddql (d q : ℤ) (col : d+2*q = 1) (weak : 3*q+1 = 1) :
    d = 1 ∧ q = 0 := by omega
theorem photon (d u q l e : ℝ) (w : 3*q+l=1) (y : 2*d+8*u+q+3*l+6*e=5) :
    (2*d+8*u+10*q+6*l+6*e)/3=8/3 := by
  linear_combination w + y/3
end Projection
#print axioms Projection.one
#print axioms Projection.yuk
#print axioms Projection.dRow
#print axioms Projection.lRow
#print axioms Projection.spread
#print axioms Projection.cap
#print axioms Projection.exclude
#print axioms Projection.ddql
#print axioms Projection.photon
