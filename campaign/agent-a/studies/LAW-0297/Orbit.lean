import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
namespace Orbit

-- All fields left handed. y=6Y and l=3(B-L).
def charge (y l : ℤ) : ℤ := (5*l-2*y)/3
theorem colorCube : (2:ℤ)-1-1=0 := by decide
theorem colorY : (2:ℤ)*1-4+2=0 := by decide
theorem weakY : (3:ℤ)*1-3=0 := by decide
theorem gravY : (6:ℤ)*1+3*(-4)+3*2+2*(-3)+6=0 := by decide
theorem cubeY : (6:ℤ)*1^3+3*(-4)^3+3*2^3+2*(-3)^3+6^3=0 := by decide
theorem witten : ((3:ℕ)+1)%2=0 := by decide
theorem allX :
    charge 1 1=1 ∧ charge (-4) (-1)=1 ∧ charge 2 (-1)= -3 ∧
    charge (-3) (-3)= -3 ∧ charge 6 3=1 ∧ charge 0 3=5 ∧
    charge 3 0= -2 := by decide
theorem residues : ((-3:ℤ)%4=1) ∧ ((5:ℤ)%4=1) := by decide
theorem count (g n p : ℤ) :
    (g*(6+3+3+2+1)+n-p)%16=(n-p-g)%16 := by omega
theorem bare15 : (15:ℤ)%16=15 ∧ (45:ℤ)%16=13 := by decide
theorem complete16 : (16:ℤ)%16=0 ∧ (48:ℤ)%16=0 := by decide
theorem minimal (n p : ℤ) (hn : 0≤n) (hp : 0≤p)
    (h : (45+n-p)%16=0) : 3≤n+p := by omega
theorem uniqueMinimal (n p : ℤ) (hn : 0≤n) (hp : 0≤p)
    (h : (45+n-p)%16=0) (low : n+p≤3) : n=3 ∧ p=0 := by omega
theorem fourPairs (n p : ℤ) (hn : 4≤n) (hp : 1≤p) : 5≤n+p := by omega
theorem spectator : (45+4-1:ℤ)%16=0 := by decide
theorem majorana (q : ℤ) (oddq : q%2=1) : (2*q)%4=2 := by omega
theorem dirac : ((-3:ℤ)+(-2)+5)%4=0 ∧ ((5:ℤ)-5)%4=0 := by decide
theorem weinberg : (2*((-3:ℤ)-2))%4=2 := by decide
theorem indexReversal (n : ℤ) : n= -n → n=0 := by omega

theorem negGram (s : ℝ) (hs : s<0) : 0+2*s+0<0 := by linarith
theorem neutral (x y : ℝ) (hx : x<0) (hy : 0<y) : x*y<0 := mul_neg_of_neg_of_pos hx hy
theorem centered (t u f g : ℝ) :
    t*(4*t-3)*f+u*(4*u-3)*g =
    t*(4*t-3)*(f-g)+(t*(4*t-3)+u*(4*u-3))*g := by ring
theorem anticorrelation (t u f g : ℝ) (h : (t-u)*(f-g)<0) :
    (4*t-3-(4*u-3))*(f-g)<0 := by linarith
theorem gramBlock (x y a b : ℝ) (h : 0≤a) :
    0≤a*x^2+2*a*b*x*y+a*b^2*y^2 := by
  nlinarith only [mul_nonneg h (sq_nonneg (x+b*y))]
theorem spin (s v t : ℝ) (hs : 0≤s) (h : v^2≤s^2) (u : 0≤t) :
    0≤t*(s+v) := by
  have hv : 0≤s+v := by nlinarith
  exact mul_nonneg u hv
theorem cutGram (x y b v : ℝ) (h : b^2+v+2*(1-x^2)*y^2≤0) :
    v≤2*(x^2-1)*y^2 := by nlinarith [sq_nonneg b]
theorem poleGram (x y c b v w : ℝ)
    (h : b^2+v+2*(1-x^2)*y^2=c^2*b^2) (k : c^2+w^2=1) :
    v+(w*b)^2=2*(x^2-1)*y^2 := by
  linear_combination h + b^2*k
theorem massRotation (a b : ℝ) :
    (2*a*b)^2+(a^2-b^2)^2=(a^2+b^2)^2 := by ring
theorem negativeSample : ((2:ℚ)*(1-7/6)*(5+7/6)-3/10)^2-
    2*((7/6)^2-1)*(7/6+2)^2= -27437/16200 := by norm_num
theorem ray (x r : ℝ) (h : 1<x) (hr : x≤r) : 1< -x^2+2*r*x := by nlinarith
theorem fluxSum (a d g : ℝ) (p : 0<g) (h : 4*a^2*d^2<g^2) :
    2*a*d<g := by nlinarith
theorem probeBound (x u v : ℝ) (eq : x^2+2*u*x=(17-3*v)/2) :
    13/2-3*v/2-x^2-2*u*x= -2 := by linarith
theorem squareConvex (x y t : ℝ) (h : 0≤t) (g : t≤1) :
    (t*x+(1-t)*y)^2≤t*x^2+(1-t)*y^2 := by
  nlinarith only [mul_nonneg (mul_nonneg h (sub_nonneg.mpr g)) (sq_nonneg (x-y))]
theorem fluxTriangle (d : ℝ) (h : d>1/2) : 1-2*d<0 := by linarith
theorem cubeSum (x y z : ℝ) :
    (x+y+z)^3-x^3-y^3-z^3=3*(x+y)*(y+z)*(x+z) := by ring
theorem rotation (x y z : ℝ) :
    (-(x+y+z)^3+15*(x+y+z)^2*x-15*(x+y+z)*x^2+x^3+
    y^3+15*y^2*z+15*y*z^2+z^3)/4=3*(x+y)*(x+z)*(y+z) := by ring
theorem maxPair (q u : ℝ) (h : 240*q^2-160*q+15=0) :
    q*(15-80*q+80*q^2)-u*(15-80*u+80*u^2)=
    80*(q-u)^2*(1-2*q-u) := by
  linear_combination (q-u)*h
theorem optimal (q u : ℝ) (h : 240*q^2-160*q+15=0) (hq : q≤1/4) (hu : u≤1/4) :
    u*(15-80*u+80*u^2)≤q*(15-80*q+80*q^2) := by
  have h1 : 0≤1-2*q-u := by linarith
  have h2 := maxPair q u h
  nlinarith only [h2,mul_nonneg (sq_nonneg (q-u)) h1]
theorem spatialLens (x : ℝ) : (1-x)^3*(1+x)=1-2*x+2*x^3-x^4 := by ring
theorem distinguish (x : ℝ) (h : 0<x) (k : x<1) : (1-x)^4<(1-x)^3*(1+x) := by
  have := sub_pos.mpr k
  nlinarith only [mul_pos h (pow_pos this 3)]
theorem metricRival (x y z : ℝ) : (x+z)*(y+z)=x*y+x*z+z*y+z^2 := by ring
theorem joint (p : ℝ) (hp : 0<p) (h : p<1) : p^4<p^3 := by
  nlinarith only [mul_pos (pow_pos hp 3) (sub_pos.mpr h)]
theorem time (t a : ℝ) : (2*t)*(a/2)=t*a := by ring
theorem scale (d a : ℝ) : (d/16)*(2*a)^4=d*a^4 := by ring
end Orbit
#print axioms Orbit.colorCube
#print axioms Orbit.colorY
#print axioms Orbit.weakY
#print axioms Orbit.gravY
#print axioms Orbit.cubeY
#print axioms Orbit.witten
#print axioms Orbit.allX
#print axioms Orbit.residues
#print axioms Orbit.count
#print axioms Orbit.bare15
#print axioms Orbit.complete16
#print axioms Orbit.minimal
#print axioms Orbit.uniqueMinimal
#print axioms Orbit.fourPairs
#print axioms Orbit.spectator
#print axioms Orbit.majorana
#print axioms Orbit.dirac
#print axioms Orbit.weinberg
#print axioms Orbit.indexReversal
#print axioms Orbit.negGram
#print axioms Orbit.neutral
#print axioms Orbit.centered
#print axioms Orbit.anticorrelation
#print axioms Orbit.gramBlock
#print axioms Orbit.spin
#print axioms Orbit.cutGram
#print axioms Orbit.poleGram
#print axioms Orbit.massRotation
#print axioms Orbit.negativeSample
#print axioms Orbit.ray
#print axioms Orbit.fluxSum
#print axioms Orbit.probeBound
#print axioms Orbit.squareConvex
#print axioms Orbit.fluxTriangle
#print axioms Orbit.cubeSum
#print axioms Orbit.rotation
#print axioms Orbit.maxPair
#print axioms Orbit.optimal
#print axioms Orbit.spatialLens
#print axioms Orbit.distinguish
#print axioms Orbit.metricRival
#print axioms Orbit.joint
#print axioms Orbit.time
#print axioms Orbit.scale
