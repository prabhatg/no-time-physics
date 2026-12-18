import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Modes

-- w is the square of the angular frequency. b is squared mixing.
def det (t a c b w y : ℝ) : ℝ :=
  (t+y)*((t+y+a)*(t+y+c)-b)+4*w*y*(t+y+a)

theorem broken (l g h s r : ℝ) :
    (2*l*s^2)*(2*h*r^2)-(2*g^2*s*r)^2 =
    4*s^2*r^2*(l*h-g^4) := by ring

theorem uniform (a c b w y : ℝ) :
    det 0 a c b w y = y*((y+a)*(y+c+4*w)-b) := by
  unfold det
  ring

theorem positiveRequiresBand (t a c b w y : ℝ) (ht : 0 ≤ t) (ha : 0 ≤ a)
    (hc : 0 ≤ c) (hw : 0 ≤ w) (hy : 0 < y) (root : det t a c b w y = 0) :
    (t+a)*(t+c) < b := by
  by_contra! bad
  have grow : 0 < (t+y+a)*(t+y+c)-b := by
    nlinarith [show 0 < y*(2*t+y+a+c) by positivity]
  have hpos : 0 < det t a c b w y := by
    unfold det
    positivity
  linarith

theorem noGrowth (t a c b w y : ℝ) (ht : 0 ≤ t) (ha : 0 ≤ a)
    (hc : 0 ≤ c) (hw : 0 ≤ w) (stable : b ≤ a*c) (root : det t a c b w y = 0) :
    y ≤ 0 := by
  by_contra! hy
  have band := positiveRequiresBand t a c b w y ht ha hc hw hy root
  nlinarith [show 0 ≤ t*(t+a+c) by positivity]

-- Positive imaginary part of the Schur complement after clearing both poles.
theorem noOffAxis (t a b w u v : ℝ) (ht : 0 ≤ t) (hb : 0 ≤ b) (hw : 0 ≤ w)
    (hv : v ≠ 0) :
    let d := (t+u)^2+v^2
    let e := (t+a+u)^2+v^2
    v*(d*e+b*d+4*w*t*e) ≠ 0 := by
  dsimp
  exact mul_ne_zero hv (ne_of_gt (by positivity))

-- Strict monotonicity along the nonnegative squared-growth axis for t>0.
theorem difference (t a b w x y : ℝ) :
    let d := (t+x)*(t+y)
    let e := (t+a+x)*(t+a+y)
    (y-x)*d*e + b*((t+a+y)-(t+a+x))*d + 4*w*(y*(t+x)-x*(t+y))*e =
      (y-x)*(d*e+b*d+4*w*t*e) := by
  dsimp
  ring

-- Dynamic recoil bounds the growth rate even if a static instability survives.
theorem recoilCap (t a c b w y : ℝ) (ht : 0 ≤ t) (ha : 0 ≤ a)
    (hc : 0 ≤ c) (hw : 0 ≤ w) (hy : 0 < y) (root : det t a c b w y = 0) :
    4*w*y < b := by
  unfold det at root
  by_contra! bad
  have one := mul_le_mul_of_nonneg_left bad (show 0 ≤ t+y by positivity)
  have two : 0 < (t+y)*(t+y+a)*(t+y+c) := by positivity
  have three : 0 ≤ 4*w*y*a := by positivity
  linarith only [root,one,two,three]

#print axioms recoilCap
#print axioms broken
#print axioms uniform
#print axioms positiveRequiresBand
#print axioms noGrowth
#print axioms noOffAxis
#print axioms difference
end Modes
