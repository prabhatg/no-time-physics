import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Pair

-- Distinct port signs leave only joint vacuum probabilities.
theorem blank (p q x y : ℝ) :
    ((1-p-q+x)-(1-p-q+y)) - ((1-p-q+y)-(1-p-q+x))=2*(x-y) := by ring

theorem fringe (a b c f x y : ℝ) (hx : x*(a-b*c)=f) (hy : y*(a+b*c)=f) :
    2*(x-y)*(a^2-b^2*c^2)=4*b*c*f := by
  linear_combination 2*(a+b*c)*hx - 2*(a-b*c)*hy

theorem antisymmetry (x y p : ℝ) : p*(x-y)+p*(y-x)=0 := by ring

-- Anticommuting sign and parity contractions yield the Bloch disk
-- via variance of x X + z Z with x = <X>, z = <Z>.
theorem disk (x z : ℝ) (hv : (x*x+z*z)^2 ≤ x*x+z*z) :
  x*x+z*z ≤ 1 := by
    by_contra! h
    nlinarith [mul_pos (show 0 < x*x+z*z-1 by linarith) (show 0 < x*x+z*z by linarith)]

theorem product (x z u v : ℝ) (ha : x*x+z*z ≤ 1) (hb : u*u+v*v ≤ 1) :
    -x*u+z*v ≤ 1 := by
  nlinarith [sq_nonneg (x+u), sq_nonneg (z-v)]

theorem mixture (x y p : ℝ) (hx : x ≤ 1) (hy : y ≤ 1) (hp : 0 ≤ p) (hq : p ≤ 1) :
    p*x+(1-p)*y ≤ 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr hy)]

theorem odd_loss (e : ℝ) : (1-2*e)^2=1-4*e*(1-e) := by ring

theorem inverse (u v : ℝ) : ((u+v)+(u-v))/2=u ∧ ((u+v)-(u-v))/2=v := by
  constructor <;> ring

theorem beat (x : ℝ) : 15*((16/15)*x-x)=x := by ring

theorem aliasPair (p q : ℝ) : (p+15/2)+(q+15/2)=p+q+15 ∧
    (p+15/2)-(q+15/2)=p-q := by constructor <;> ring

theorem scale (w t k r a b : ℝ) (h : a*b=1) :
   (a*w)*(b*t)+(a*k)*(b*r)=w*t+k*r := by
  linear_combination (w*t+k*r)*h
#print axioms blank
#print axioms fringe
#print axioms antisymmetry
#print axioms disk
#print axioms product
#print axioms mixture
#print axioms odd_loss
#print axioms inverse
#print axioms beat
#print axioms aliasPair
#print axioms scale
end Pair
