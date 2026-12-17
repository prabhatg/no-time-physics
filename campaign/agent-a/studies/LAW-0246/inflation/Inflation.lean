import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inflation

-- p = Y_N and f = (ρ-3P)/(3M²m²). Both sides equal B*p_N.
theorem changeVariable (b y p f : ℝ) :
    f-y-3*b*p-(y/2-2*b)*p = f-y-(b+y/2)*p := by ring

theorem radiationFloor (b y f : ℝ) (hb : 0 < b) (hf : 0 ≤ f) :
    0 < f-y-(b+y/2)*(-2) := by linarith

theorem radiationCeiling (b y p : ℝ) (hy : 0 ≤ y) (hp : -2 ≤ p) :
    0-y-(b+y/2)*p ≤ -b*p := by
  nlinarith [mul_nonneg hy (show 0 ≤ p+2 by linarith)]

theorem lag (b y p : ℝ) (hp : -2 ≤ p) :
    y-4*b-p/4 ≤ -4*(b-y/4)+1/2 := by linarith

theorem accelerated (b y : ℝ) (hy : 10 ≤ y) (hz : b-y/4 ≤ 1) :
    2*b < y := by linarith

theorem vacuumControl (b : ℝ) :
    (1+4*b)*b = b+(4*b)^2/4 ∧ 4*b-4*b = 0 := by
  constructor <;> ring

theorem traceControl (density pressure : ℝ)
    (ha : density+3*pressure < 0) :
    2*density < density-3*pressure := by linarith

theorem stationaryLimit (u h : ℝ)
    (he : h^2*(1+4*u^2) = u^2) : 4*h^2 < 1 := by
  by_contra habs
  have hh : 1 ≤ 4*h^2 := by linarith
  nlinarith [mul_le_mul_of_nonneg_right hh (sq_nonneg u)]

#print axioms changeVariable
#print axioms radiationFloor
#print axioms radiationCeiling
#print axioms lag
#print axioms accelerated
#print axioms vacuumControl
#print axioms traceControl
#print axioms stationaryLimit
end Inflation
