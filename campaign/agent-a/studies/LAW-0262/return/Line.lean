import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Line

theorem maximum (r a : ℝ) (hr : 0 ≤ r) (ha : 0 ≤ a) (h : 3*a^2=1) :
    8*r*(1-r^2) ≤ 16*a/3 := by
  have h0 := mul_nonneg (sq_nonneg (r-a)) (show 0 ≤ r+2*a by positivity)
  nlinarith [congrArg (fun s => r*s) h, congrArg (fun s => a*s) h]

theorem gap (r a k : ℝ) (hr : 0 ≤ r) (ha : 0 ≤ a) (h : 3*a^2=1)
    (hk : 39/5 ≤ k^2) : 4 < k^2-8*r*(1-r^2) := by
  have ht : a ≤ 3/5 := by nlinarith
  linarith [maximum r a hr ha h]

theorem crossTerm (p v : ℝ) :
    2*p*v ≤ p^2 + v^2 ∧ -(p^2+v^2) ≤ 2*p*v := by
  constructor
  · nlinarith [sq_nonneg (p-v)]
  · nlinarith [sq_nonneg (p+v)]

-- p = displacement times reference frequency, v = velocity.
theorem rateCap (p v d h s : ℝ) (hd : 0 ≤ d) (hh : 0 ≤ h) :
    s*(p^2-v^2) + 2*d*p*v - 6*h*v^2 ≤ (|s|+d)*(p^2+v^2) := by
  have l := mul_nonneg (show 0 ≤ |s| - s by linarith [le_abs_self s]) (sq_nonneg p)
  have r := mul_nonneg (show 0 ≤ |s| + s by linarith [neg_le_abs s]) (sq_nonneg v)
  have m := mul_nonneg hd (sq_nonneg (p-v))
  have n := mul_nonneg hh (sq_nonneg v)
  linarith only [l,r,m,n]

theorem torque (x y a : ℝ) : x*(a*y)-y*(a*x) = 0 := by ring
theorem antisym (x y u v : ℝ) : x*(v-y)-y*(u-x) + u*(y-v)-v*(x-u) = 0 := by ring
theorem projection (x y u v : ℝ) (hz : x=0) (h : x*v-y*u ≠ 0) :
    y ≠ 0 := by
  intro e
  apply h
  rw [hz,e]
  ring
theorem paired (p q u v : ℝ) :
    (p^2+q^2+u^2+v^2)^2-(2*(p*v-q*u))^2 =
    (p^2+q^2-u^2-v^2)^2 + (2*(p*u+q*v))^2 := by ring

theorem squeeze (r s : ℝ) (h : r*s=1) :
    ((r-s)/4)^2=((r+s-2)/4)*((r+s-2)/4+1) := by nlinarith

end Line
#print axioms Line.maximum
#print axioms Line.gap
#print axioms Line.crossTerm
#print axioms Line.rateCap
#print axioms Line.torque
#print axioms Line.antisym
#print axioms Line.projection
#print axioms Line.paired
#print axioms Line.squeeze
