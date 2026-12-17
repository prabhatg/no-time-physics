import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Axial

theorem exchange (q w u d : ℝ) :
    -q*w+u*(2*q-d*u) = -q*(w-2*u)-d*u^2 := by ring

theorem washout (q w u x d : ℝ) (h : q=x*(w-2*u)) (hx : 0≤x) (hd : 0≤d) :
    -q*w+u*(2*q-d*u)≤0 := by
  rw [exchange,h]
  nlinarith [mul_nonneg hx (sq_nonneg (w-2*u)), mul_nonneg hd (sq_nonneg u)]

theorem shared (q w u v r : ℝ) :
    -q*w+2*q*u+2*q*v+2*q*r= -q*(w-2*(u+v+r)) := by ring

theorem equilibrium (q w u x y : ℝ) (h : q=x*(w-2*u)) (k : 2*q=y*u) :
    q*(y+4*x)=x*y*w := by
  linear_combination y*h+2*x*k

theorem conserved (q : ℝ) (h : 2*q=0) : q=0 := by linarith

theorem dcCap (x y g z : ℝ) (h : g*(y+4*x+z)=x*y)
    (hx : 0≤x) (hy : 0<y) (hz : 0≤z) : 4*g < y := by
  have h1 : 0<y+4*x+z := by positivity
  apply lt_of_mul_lt_mul_right _ h1.le
  nlinarith [mul_nonneg hy.le hz]

theorem realPart (a b r : ℝ) (ha : 0<a) (h : r*(a^2+b^2)=a) : 0<r := by
  by_contra! h0
  nlinarith [mul_nonpos_of_nonpos_of_nonneg h0 (show 0≤a^2+b^2 by positivity)]

theorem fluctuation (r a b s t : ℝ) (h : r*(a^2+b^2)=a)
    (k : s*(a^2+b^2)=2*t*a) (ha : 0<a) : s=2*t*r := by
  have hz : (s-2*t*r)*(a^2+b^2)=0 := by linear_combination k-2*t*h
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_right (by positivity))

theorem normBound (x y a : ℝ) (ha : -144≤a) (hb : a≤144) :
    2*x*y*(1+a/144) ≤ 24*(x^2+y^2/144) := by
  by_cases h : 0≤x*y
  · nlinarith [sq_nonneg (12*x-y),mul_nonneg h (sub_nonneg.mpr hb)]
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h)
      (show 0≤1+a/144 by linarith),sq_nonneg x,sq_nonneg y]

theorem diffusion (x y b : ℝ) (hb : 0≤b) : b*x^2 ≤ b*(x^2+y^2/144) := by
  nlinarith [mul_nonneg hb (sq_nonneg y)]

theorem kick (q d v a w h f : ℝ) (hp : v*d= -a*q) (hu : f*w= -q)
    : v*d*h=a*f*w*h := by
  rw [hp];linear_combination -a*h*hu

theorem reversal (a b c d r : ℝ) :
    (a+b*r)^2-(c-d*r)^2=(a-c+(b+d)*r)*(a+c+(b-d)*r) := by ring

theorem squaredControl (a c : ℝ) (ha : a>3) (hc : c<0.03) :
    100*c<a := by linarith
#print axioms exchange
#print axioms washout
#print axioms shared
#print axioms equilibrium
#print axioms conserved
#print axioms dcCap
#print axioms realPart
#print axioms fluctuation
#print axioms normBound
#print axioms diffusion
#print axioms kick
#print axioms reversal
#print axioms squaredControl
end Axial
