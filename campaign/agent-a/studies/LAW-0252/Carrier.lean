import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Carrier
theorem swap (a b c : ℝ) :
  (a+b+2*c)/2+(a+b-2*c)/2 = a+b ∧
  ((a+b+2*c)/2-(a+b-2*c)/2)^2+4*((a-b)/2)^2=4*c^2+(a-b)^2 := by
  constructor <;> ring

theorem matched (p mu l : ℝ) (hp : p>0) (a : l=p) (b : l^2=p*(mu-p)) :
    mu=2*p := by
  have h : p*(mu-2*p)=0 := by rw [a] at b; linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hp.ne')

theorem saturation (u : ℝ) : 12*(3*u^2)=(6*u)^2 := by ring

theorem overlap (c : ℝ) (h : -1<c) : 0 < ((1+c)/2)^2 := by
  exact sq_pos_of_pos (by linarith)

theorem crossNorm (x y z : ℝ) (h : -x*y ≤ z) :
    (x-y)^2 ≤ x^2+y^2+2*z := by linarith

theorem three (x y z : ℝ) :
    (x+y+z)^2 ≤ 3*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (x-y),sq_nonneg (y-z),sq_nonneg (z-x)]

theorem shell (a b n u v j : ℝ) (hn : 2≤n) (hu : u^2≤a*b)
    (hv : u^2≤n*v) (hj : a*b+2*v-u^2+(a-b)^2≤j) :
    (a+b)^2 ≤ 2*n*j := by
  nlinarith only [hu,hv,mul_le_mul_of_nonneg_left hj (show 0≤n by linarith),
    mul_nonneg (show 0≤n-2 by linarith) (show 0≤a*b-u^2 by linarith),
    sq_nonneg (a-b),mul_nonneg (show 0≤n-1 by linarith) (sq_nonneg (a-b))]

theorem meanFloor (n j rho avg : ℝ) (hn : 0<n) (hr : 0<rho)
    (b : rho^2≤2*n*j) (c : j≤n*rho*avg) : rho≤2*n^2*avg := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith only [b,mul_le_mul_of_nonneg_left c hn.le]

theorem convexFactor (a x : ℝ) (ha : 0≤a) (hx : 0<x) :
    0 ≤ a*(x+a) := by positivity

theorem ehEnergy (e b s : ℝ) :
  4*e*(e-b)+14*s^2-((e-b)^2+7*s^2)=(e-b)*(3*e+b)+7*s^2 := by ring

theorem legendre (d j l : ℝ) : -d*j - (-d*j + l) = -l := by ring

theorem anomaly (s n k gamma : ℝ) :
    k*n*s-n*(k*s-gamma*n)=gamma*n^2 := by ring

theorem weighted (a b x y t : ℝ) (ha : 0≤a) (hb : 0≤b)
    (hx : t≤x) (hy : t≤y) : t*(a+b)≤a*x+b*y := by nlinarith

theorem oscillator (n e v s p b mu c : ℝ) :
    e*((mu-p)*b-n*v-c)+b*(p*e)+n*v*e+s = mu*e*b+s-c*e := by ring

theorem invariant (P U n E h g d S : ℝ) :
    2*U*(-4*h*U-g*U+d*S)+2*n*P*E+2*h*(U^2-P^2)-
    2*P*(n*E-(4*h+g)*P) = 2*d*U*S-(6*h+2*g)*(U^2-P^2) := by ring

theorem rest (w n h g d u s : ℝ) :
   2*d*s*u-(6*h+2*g)*w-2*d^2*n*(s-(3*h+g)*n)=
   2*d*s*(u-d*n)-(6*h+2*g)*(w-d^2*n^2) := by ring

theorem reciprocalRate (z o dz do' : ℝ) (h : z*o=1) (k : dz*o+z*do'=0) :
    dz = -z^2*do' := by
  linear_combination z*k - dz*h

theorem wave (y v h : ℝ) :
   2*y*v+2*v*(-y-3*h*v)+3*(y/2-2*h^2)*y*v+
   3*h*(v^2+y*(-y-3*h*v))-3*y^2*v/2+
   3*h*(y^2+v^2+3*h*y*v-y^3/2) = -6*h^2*y*v-3*h*y^3/2 := by ring

theorem acceleration (h y v b : ℝ) (a : (1+y)*h^2+h*v=b+y^2/4)
    (l : h≥19/100) (p : y≥-51/1000) (q : v≥-51/1000)
    (r : y≤51/1000) (w : b≤12/1000) : False := by
  nlinarith [mul_nonneg (show 0 ≤ y+51/1000 by linarith) (sq_nonneg h)]

theorem recordAlias (x g : ℝ) : (x+g)-g=x := by ring
#print axioms swap
#print axioms matched
#print axioms saturation
#print axioms overlap
#print axioms crossNorm
#print axioms three
#print axioms shell
#print axioms meanFloor
#print axioms convexFactor
#print axioms ehEnergy
#print axioms legendre
#print axioms anomaly
#print axioms weighted
#print axioms oscillator
#print axioms invariant
#print axioms rest
#print axioms reciprocalRate
#print axioms wave
#print axioms acceleration
#print axioms recordAlias
end Carrier
