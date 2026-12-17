import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Route

theorem selective (a b c u v w : ℝ)
    (ha : a^2+b^2+c^2 ≤ 1) (hu : u^2+v^2+w^2 ≤ 1) :
    a*u+b*v+c*w ≤ 1 := by
  nlinarith [sq_nonneg (a-u), sq_nonneg (b-v), sq_nonneg (c-w)]

theorem six (p a b c u v w : ℝ) :
    (p*((1+a)*u-(1-a)*u+(1+b)*v-(1-b)*v+(1+c)*w-(1-c)*w))/6 =
    p*(a*u+b*v+c*w)/3 := by ring

theorem decompose (a m n : ℝ) :
    ((1+a)*m + (1-a)*n)/2 = (m+n)/2 + a*((m-n)/2) := by ring

theorem orthogonal (x y z : ℝ) :
    (x+y+z)^2+(x-y-z)^2+(-x+y-z)^2+(-x-y+z)^2 = 4*(x^2+y^2+z^2) := by ring

theorem sumsq (p q r s : ℝ) :
    (p+q+r+s)^2 ≤ 4*(p^2+q^2+r^2+s^2) := by
  nlinarith [sq_nonneg (p-q), sq_nonneg (p-r), sq_nonneg (p-s),
    sq_nonneg (q-r), sq_nonneg (q-s), sq_nonneg (r-s)]

theorem bit (p q r s : ℝ) (h : p^2+q^2+r^2+s^2 ≤ 12) :
    3*((p+q+r+s)/12)^2 ≤ 1 := by
  nlinarith [sumsq p q r s]

theorem shutter (t d : ℝ) : t + (1-t)*d - d = t*(1-d) := by ring

theorem ratio (a b c d g h : ℝ) (hg : g ≠ 0)
    (ha : g*a=h*c) (hb : g*b=h*d) :
    a*d=b*c := by
  apply mul_left_cancel₀ hg
  linear_combination d*ha - c*hb

theorem bypass (w p : ℝ) (hq : p ≤ 1)
    (hw : w ≤ 578/1000) (hs : 3/5 < (1-p)*w+p) : 11/211 < p := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr hw)]

end Route
#print axioms Route.selective
#print axioms Route.six
#print axioms Route.decompose
#print axioms Route.orthogonal
#print axioms Route.sumsq
#print axioms Route.bit
#print axioms Route.shutter
#print axioms Route.ratio
#print axioms Route.bypass
