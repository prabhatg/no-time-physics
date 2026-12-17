import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Arrival

theorem coherent (p u v : ℝ) (hu : 0 ≤ u) (h : u = v)
    (hn : u+v ≤ 1) (hp : p ≤ u^2+v^2) : p ≤ 1/2 := by
  nlinarith [mul_nonneg hu (show 0 ≤ 1-2*u by linarith),
    congrArg (fun x : ℝ => x^2) h]

theorem ratio (r t a q z : ℝ) (ha : 0 < a)
    (h : a*r-a*q*t = a*z) : r = q*t+z := by
  apply mul_left_cancel₀ (ne_of_gt ha)
  linarith

theorem hazard (g t p z : ℝ) (_hp : 0 ≤ p) (hz : 0 ≤ z)
    (h : g ≥ z*t) (ht : p ≤ t) : (1+z)*p ≤ g+t := by
  nlinarith

theorem exposed (p w n : ℝ) (_hp : 0 < p) (hw : 0 < w)
    (h : p+n*p/w ≤ 1) : n*p ≤ w*(1-p) := by
  have h' : n*p/w ≤ 1-p := by linarith
  nlinarith [(div_le_iff₀ hw).mp h']

theorem support (x y f d m a : ℝ) (hd : d ≤ m) (hy : 0 ≤ y)
    (ha : a ≥ f+m*y-x) : a ≥ f+d*y-x := by nlinarith

theorem plateau (t u z q : ℝ) (ht : 0 < t) (hu : u ≤ 1) (htu : t ≤ u)
    (hz : 0 < z) (hq : q*t=(z+u)*(1-t)) :
    q*u ≥ (z+t)*(1-u) := by
  have e : 0 ≤ (u-t)*(z+t+u*(1-t)) := by
    apply mul_nonneg (by linarith)
    nlinarith
  apply le_of_mul_le_mul_left _ ht
  nlinarith [congrArg (fun x : ℝ => x*u) hq]

#print axioms coherent
#print axioms ratio
#print axioms hazard
#print axioms exposed
#print axioms support
#print axioms plateau
end Arrival
