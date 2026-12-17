import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Cohort

theorem comoving (a h k b e : ℝ) :
    2*h*a^2*b + a*((k*e)-(2*h*a*b)) = k*a*e := by ring

theorem canonical (a h q e : ℝ) :
    h*a*q + a*(e-h*q) - a*e = 0 := by ring

theorem paid (e y d s : ℝ) (h : y^2=e^2-2*d*s) :
    y^2/2+d*s=e^2/2 := by linarith

theorem discreteEnergy (d z b x k t u v j : ℝ)
   (hc : x-b=t*(d+z)/2) (he : z-d= -t*(k^2*(b+x)/2+j))
   (hm : v-u=j*(x-b)) :
    z^2/2+k^2*x^2/2+v=d^2/2+k^2*b^2/2+u := by
  linear_combination (k^2*(b+x)/2+j)*hc + ((d+z)/2)*he + hm

theorem prefixEnergy (x a b p q : ℝ) :
    x*a-p + q-x*b = x*(2*a-(a+b))-(2*p-(p+q)) := by ring

theorem massFloor (P M E : ℝ) (hp : 0≤P) (hm : 0≤M)
    (he : E^2=P^2+M^2) (h : 0≤E) :
    P≤E ∧ E≤P+M := by
  constructor <;> nlinarith [mul_nonneg hp hm]

theorem separation (x y z w : ℝ) (hw : 0≤w) :
    w*(y-x) ≤ w*|z-x| + w*|z-y| := by
  have g : y-x ≤ |z-x| + |z-y| := by linarith [le_abs_self (z-x),neg_le_abs (z-y)]
  linarith only [mul_le_mul_of_nonneg_left g hw]

theorem synchronized (x y z : ℝ) (ha : z-x=0) (hb : z-y=0) : x=y := by linarith

theorem pulse (x y a b : ℝ) : a*(x-y)+b*(x-y)=(a+b)*(x-y) := by ring

theorem opposite (x a b : ℝ) (h : 0<a) (g : 0<b) :
    a*(x-(x-b))+a*(x-(x+b))=0 ∧ 0<2*a*b := by
  constructor
  · ring
  · positivity

theorem variance (a b u v : ℝ) :
    (a+b)*(a*u^2+b*v^2)-(a*u+b*v)^2=a*b*(u-v)^2 := by ring

theorem crossSection (a b m : ℝ) (hm : 0<m) (ha : m≤a) (hb : m≤b) :
   m*(a+b) ≤ 2*a*b := by nlinarith

theorem peakCeiling (n M t p : ℝ) (hn : 0≤n) (ht : 0≤t)
    (hp : n≤p) (h : M≤n^2*t) : M≤p^2*t := by
  exact h.trans (mul_le_mul_of_nonneg_right (by nlinarith) ht)
#print axioms comoving
#print axioms canonical
#print axioms paid
#print axioms discreteEnergy
#print axioms prefixEnergy
#print axioms massFloor
#print axioms separation
#print axioms synchronized
#print axioms pulse
#print axioms opposite
#print axioms variance
#print axioms crossSection
#print axioms peakCeiling
end Cohort
