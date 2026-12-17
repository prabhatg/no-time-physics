import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Release
-- right multiplication of a triangular block by a proper rotation
theorem det (a b d x y : ℝ) (h : x^2+y^2=1) :
    (a*x+b*y)*(d*x)-(-a*y+b*x)*(d*y)=a*d := by
  linear_combination a*d*h
theorem gramNorm (a b x y : ℝ) (h : x^2+y^2=1) :
    (a*x+b*y)^2+(-a*y+b*x)^2=a^2+b^2 := by
  linear_combination (a^2+b^2)*h
theorem gramMix (a b d x y : ℝ) (h : x^2+y^2=1) :
    (a*x+b*y)*(d*y)+(-a*y+b*x)*(d*x)=b*d := by
  linear_combination (b*d)*h
theorem derivative (p h x y : ℝ) (c : x^2+y^2=1) :
    (p*y+h*x)*x-(p*x-h*y)*y=h := by
  linear_combination h*c
theorem compensator (m h k : ℝ) : (m*h-m*k)^2=m^2*(h-k)^2 := by ring
theorem momentum (x t : ℝ) :
    (1-(x^2+t^2)-t^2)^2-4*(x^2+t^2)*t^2=(1-x^2)^2-4*t^2 := by ring
theorem split (u t : ℝ) (h : u^2-4*t^2≥0) :
    u≥2*t ∨ u≤ -(2*t) := by
  by_contra! q
  nlinarith [mul_pos (sub_pos.mpr q.1) (sub_pos.mpr q.2)]
theorem energy (v w a b g d l r : ℝ) :
    (-b*(v+w+a)-3*g)+(b*v-l-4*d)+(b*w-r)+(b*a+l+r)= -3*g-4*d := by ring
theorem branch (V L D A : ℝ) (h : V*(L+D+A)=L)
    (hp : 0<L+D+A) (hb : L≤6*(D+A)) :
    7*V≤6 := by
  apply le_of_mul_le_mul_right _ hp
  linarith
theorem floor (V D C : ℝ) (hc : 0<C) (hv : 0<V)
    (u : 7*V≤6) (h : D*V≥C*(1-V)) : 6*D≥C := by
  apply le_of_mul_le_mul_right _ hv
  nlinarith [mul_le_mul_of_nonneg_left u hc.le]
theorem threshold (v g d : ℝ)  :
    g*(1-v)<d*v ↔ g<(g+d)*v := by constructor <;> intro h <;> linarith
theorem wfloor (v a u g m : ℝ) (h : v+a+u=1)
    (hu : 0≤u) (hc : g≤m) : g*(1-v)≤g*a+m*u := by
  rw [show 1-v=a+u by linarith, mul_add]
  nlinarith [mul_le_mul_of_nonneg_right hc hu]
theorem ignition (U H X t r : ℝ) (hH : 0<H) (hr : 0≤r) (h : X≤H*U)
    (p : r*U<4*t) : r*X-4*t*H<0 := by
  nlinarith [mul_le_mul_of_nonneg_left h hr,mul_lt_mul_of_pos_left p hH]
theorem balance (v w a l r d : ℝ) :
    (v-l)+(w-r)+(a+l+r)-d=v+w+a-d := by ring
theorem entropy (x y c : ℝ) (hx : 0<x) (hy : 0<y) (hc : 0≤c) :
    0≤c*(x^4-y^4)*(x-y) := by
  rw [show c*(x^4-y^4)*(x-y)=c*(x-y)^2*(x+y)*(x^2+y^2) by ring]
  positivity
theorem equalPole (m s r t : ℝ) (hr : r*s=1) :
    (r^3*t)*(s^3*m)=t*m := by
  rw [show (r^3*t)*(s^3*m)=(r*s)^3*(t*m) by ring, hr]; ring
theorem ratio (m y a b : ℝ) (h : m*y=1) : (m*a)*(y*b)=a*b := by
  rw [show (m*a)*(y*b)=(m*y)*(a*b) by ring,h];ring
end Release
#print axioms Release.det
#print axioms Release.gramNorm
#print axioms Release.gramMix
#print axioms Release.derivative
#print axioms Release.compensator
#print axioms Release.momentum
#print axioms Release.split
#print axioms Release.energy
#print axioms Release.branch
#print axioms Release.floor
#print axioms Release.threshold
#print axioms Release.wfloor
#print axioms Release.ignition
#print axioms Release.balance
#print axioms Release.entropy
#print axioms Release.equalPole
#print axioms Release.ratio
theorem Release.diagMax (w : ℝ) (lo : 0≤w) (hi : w≤1) :
    3125*w^3*(1-w)^2 ≤ 108 := by
  have h1 : 0≤1-w := by linarith
  have h2 : 0≤(5*w-3)^2*(125*w^2*(1-w)+25*w*(1-w)+15*w+12) := by positivity
  linarith
#print axioms Release.diagMax
