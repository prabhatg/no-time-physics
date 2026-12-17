import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace Wall

theorem energyBound (u v : ℝ) : (u^2+v^2)/2 ≥ u*v := by
  nlinarith [sq_nonneg (u-v)]

theorem pressure (a b g : ℝ) (L : b^2=a^2+g) : b^2-a^2=g := by linarith

theorem translated (d x j : ℝ) :
    ((d-x)^2+x^2)/2-2*j*x =
      d^2/4-d*j-j^2+(x-(d/2+j))^2 := by ring

theorem smooth (x : ℝ) (p : 0 ≤ x) (_q : x ≤ 1) :
    4*(1-x^7) ≤ 7*(1-x^4) := by
  have h : 0 ≤ (1-x)^2*(3+6*x+9*x^2+12*x^3+8*x^4+4*x^5) := by
    have : 0 ≤ x^3 := pow_nonneg p 3
    have : 0 ≤ x^5 := pow_nonneg p 5
    exact mul_nonneg (sq_nonneg _) (by linarith [sq_nonneg x,pow_nonneg p 4,pow_nonneg p 3])
  linarith

theorem boost (v g e : ℝ) (h : g^2*(1-v^2)=1) :
    v^2*g^2*e-g^2*e = -e := by linear_combination -e*h

theorem speed (v g w : ℝ) :
    g*v*w/2+g*v*w/2=g*v*w := by ring

theorem cancel (b v g t : ℝ) : g*v*b*t-g*v*b*t=0 := by ring

theorem kinetic (v g a w : ℝ) (h : w*g=1) :
    (g*v*a)^2*w=g*(v*a)^2 := by linear_combination g*(v*a)^2*h

theorem contact (g v a j w : ℝ) (h : w*g=1) :
    ((g*v*a)^2+(2*j)^2+(2*g*j)^2)*w/2 =
      g*(v*a)^2/2 + 2*j^2*(g+w) := by
  linear_combination (g*(v*a)^2/2+2*g*j^2)*h

theorem nonlinear (x a u : ℝ) (h : |x| ≤ a*u) (q : 0 ≤ u)
    (p : 0 ≤ a) : x^2 ≤ a^2*u^2 := by
  nlinarith [sq_abs x, mul_nonneg p q, abs_nonneg x]

theorem normError (r t e : ℝ) (u : r ≤ t+e)
    (v : t ≤ r+e) (p : 0 ≤ r) (q : 0 ≤ t) (h : 0 ≤ e) :
    |r^2-t^2| ≤ 2*t*e+e^2 := by
  rw [abs_le]
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right v (show 0≤t+r by linarith),
               mul_le_mul_of_nonneg_left u h]
  · nlinarith

theorem restBound (x y w : ℝ) (h : 1 ≤ w) (p : 0 ≤ x) (q : 0 ≤ y) :
    x/w+w*y ≤ x+w^2*y := by
  have hp : 0 < w := by linarith
  have h₁ : x/w ≤ x := (div_le_iff₀ hp).mpr (by nlinarith)
  linarith [mul_le_mul_of_nonneg_right (show w ≤ w^2 by nlinarith) q]

theorem suppression (j v g : ℝ) (h : g^2*(1-v^2)=1) :
    g^2*j^2*(2-v^2) = j^2*(g^2+1) := by linear_combination j^2*h
#print axioms energyBound
#print axioms pressure
#print axioms translated
#print axioms smooth
#print axioms boost
#print axioms speed
#print axioms cancel
#print axioms kinetic
#print axioms contact
#print axioms nonlinear
#print axioms normError
#print axioms restBound
#print axioms suppression
end Wall
