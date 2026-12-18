import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Checker

def orbit (x y : ℝ) (n : ℕ) : ℝ := (x+y)^n+(x-y)^n+(-x+y)^n+(-x-y)^n
def roots (x y z w : ℝ) (n : ℕ) : ℝ :=
  orbit x y n + orbit x z n + orbit x w n + orbit y z n + orbit y w n + orbit z w n

theorem moment2 (x y z w : ℝ) :
    roots x y z w 2 = 12*(x^2+y^2+z^2+w^2) := by unfold roots orbit; ring

theorem moment4 (x y z w : ℝ) :
    roots x y z w 4 = 12*(x^2+y^2+z^2+w^2)^2 := by unfold roots orbit; ring

set_option maxHeartbeats 800000 in
theorem moment6 (x y z w : ℝ) :
    roots x y z w 6 = 60*(x^2+y^2+z^2+w^2)*(x^4+y^4+z^4+w^4)
    -48*(x^6+y^6+z^6+w^6) := by unfold roots orbit; ring

theorem groupCount : 2^4 * 24 + 16*6*4*2 = (1152:ℕ) := by decide
theorem triangles : 12*8/3=(32:ℕ) := by decide

theorem forbidden (a b : ℝ) (h : a+b=a+b*(4*(1/2:ℝ)^4)) : b=0 := by linarith

theorem projection (d l m h a : ℝ) (e : d= -h/3) :
    d*a-2*l*m-2*l^2-(d*a-2*l*m)/3+(2*h*a-2*m^2)/9 =
      -2*(l+m/3)^2 := by rw [e];ring

theorem face (b z : ℝ) (h : z*b=2-b) :
    z*(2+b)+2*b*(2+z)=(2+z)*(2+b) := by linarith

theorem sextic (x y z : ℝ) :
    (x+y+z)^3-(x^3+y^3+z^3)=3*(x+y)*(x+z)*(y+z) := by ring

theorem sexticSign (x y z : ℝ) (hx : 0<x) (hy : 0<y) (hz : 0≤z) :
    0<(x+y+z)^3-(x^3+y^3+z^3) := by rw [sextic];positivity

theorem equalSplit (x : ℝ) : x^5+(1-x)^5=1-5*(x*(1-x))+5*(x*(1-x))^2 := by ring
theorem threshold (u : ℝ) : 1-16*(1-5*u+5*u^2)= -5*(1-4*u)*(3-4*u) := by ring
theorem share (x : ℝ) : x*(1-x)≤1/4 := by nlinarith [sq_nonneg (x-1/2)]
theorem noConversion6 (u : ℝ) (hu : u≤1/4) : 1≤16*(1-5*u+5*u^2) := by
  have h1 : 0≤1-4*u := by linarith
  have h2 : 0≤3-4*u := by linarith
  nlinarith [mul_nonneg h1 h2]

theorem soft6 (y : ℝ) :
    80-(16*(1+y+y^2+y^3+y^4)-(1-y)^4) =
      (1-y)*(65+45*y+35*y^2+15*y^3) := by ring

theorem emission6 (y : ℝ) (hy : 0≤y) (h : y≤1) :
    y*(16*(1+y+y^2+y^3+y^4)-(1-y)^4)≤80 := by
  have hn : 0≤1-y := by linarith
  have hp : 0≤(1-y)*(65+45*y+35*y^2+15*y^3) := by positivity
  nlinarith [mul_nonneg hy hp, congrArg (fun x : ℝ => y*x) (soft6 y)]

theorem closePair (a b : ℝ) (ha : 0≤a) (hb : a≤b) (u : ℝ) (hu : 0≤u) :
    a*(1-3*u)≤b := by nlinarith

theorem closeEmission (a b : ℝ) (ha : 0≤b) (hb : b≤a) (y : ℝ) (hy : 0≤y) :
    b*(1-y)^2≤a*(1+y+y^2) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (show 0≤1+y+y^2 by positivity)]

theorem pairOpen (a b u : ℝ) (h : b<a) (e : 6*a*u=a-b) :
    b<a*(1-3*u) := by linarith

theorem emissionOpen (a b y : ℝ) (h : a<b) (e : 2*(2*b+a)*y=b-a) :
    a*(1+y+y^2)<b*(1-y)^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr h.le) (sq_nonneg y)]

theorem closure (a b : ℝ) (ha : 0≤a) (hb : 0≤b) :
    ((∀ u : ℝ, 0≤u → u≤1/4 → a*(1-3*u)≤b) ∧
    (∀ y : ℝ, 0≤y → y≤1 → b*(1-y)^2≤a*(1+y+y^2))) ↔ a=b := by
  constructor
  · intro h
    have h1 := h.1 0 le_rfl (by norm_num)
    have h2 := h.2 0 le_rfl (by norm_num)
    linarith
  · intro e
    exact ⟨fun u hu _ => closePair a b ha e.le u hu, fun y hy _ => closeEmission a b hb e.ge y hy⟩

theorem hankel (f : ℕ → ℝ) (i j : ℕ) :
    f ((i+1)+j)=f (i+(j+1)) := by congr 1; omega

theorem atom (x z : ℝ) :
    z^2*(2*x-z) = (1-z^2+z^2) * z - z*(1-2*x*z+z^2) := by ring

theorem spectralWeight (w z : ℝ) (hw : 0<w) (hz : z≠0) :
    0<w/z^2 := by positivity

theorem width (h l : ℤ) (he : Even h) (h1 : h≤l+2) (h2 : l≤2)
    (exc : h=4 → l=2 → False) : h≤2 := by
  obtain ⟨k,hk⟩ := he
  by_contra hn
  exact exc (by omega) (by omega)

theorem contact (r s c : ℝ) (hr : 0<r) (hs : s<0) (hc : 0<c) :
    c*r*s<0 := mul_neg_of_pos_of_neg (by positivity) hs

theorem edge (a b d e : ℝ) (h : b^2=d*a^2) (g : b^2=e*a^2)
    (ne : d≠e) : a=0 := by
  by_contra h'
  exact (mul_ne_zero (sub_ne_zero.mpr ne) (pow_ne_zero 2 h')) (by linarith)

theorem shell4 (a b c d : ℝ) (h : b^2=8*a^2) (j : d*b=6*c*a)
    (k : d^2-6*c^2+2*b^2-8*a^2=0)
    (m : d^2+d*b-5*c^2-4*c*a=0) : a=0 := by
  by_contra ha
  have e : 8*d^2=36*c^2 := by
    apply mul_right_cancel₀ (pow_ne_zero 2 ha)
    linear_combination (d*b+6*c*a)*j - d^2*h
  have q : 3*c^2=16*a^2 := by linarith
  have z : c*(c-4*a)=0 := by linarith
  rcases mul_eq_zero.mp z with hz|hz
  · rw [hz] at q; nlinarith [sq_pos_of_ne_zero ha]
  · have : c=4*a := by linarith
    rw [this] at q; nlinarith [sq_pos_of_ne_zero ha]

theorem time (f t : ℝ) : (2*f)*(t/2)=f*t := by ring
theorem ruler (q x : ℝ) : (2*q)*(x/2)=q*x := by ring
theorem fisher (x y : ℝ) : (16*x)*y-(4*x)*(4*y)=0 := by ring
theorem cubicHarmonic (c : ℝ) :
    -(9-15*c)/24 = (5/8)*(c-3/5) := by ring

theorem staticD4 (c d : ℝ) :
    -(105*c-63)/72+(-945*d+1575*c-540)/180 =
    -21*d/4+175*c/24-17/8 := by ring

theorem walkRank (n r x y z u v w : ℕ) (h : x+y+z+u+v+w≤n)
    (a : r≤x) (b : r≤y) (c : r≤z) (d : r≤u) (e : r≤v) (f : r≤w) :
    6*r≤n := by omega

theorem determinant (a b : ℝ) (h : a^2+b^2=1) :
    a*(-a)-b*b= -1 := by linarith

theorem longitudinal (p k l j m u : ℝ) (hp : p= -m) (h : j+k=2*l+4*u) :
    8*m+4*p+4*l-3*k-j=2*m+2*(l+m-k)-4*u := by linarith

theorem combine (x w r : ℝ) (e : r^2=1-2*x*w) :
    (2*(1-r)-2*x*w)*(1+r)^2=4*x^2*w^2 := by
  linear_combination -(2+2*r+2*x*w)*e

theorem logSlope : (2:ℝ)*(2/3+4/15)=28/15 := by norm_num
end Checker
#print axioms Checker.moment2
#print axioms Checker.moment4
#print axioms Checker.moment6
#print axioms Checker.groupCount
#print axioms Checker.triangles
#print axioms Checker.forbidden
#print axioms Checker.projection
#print axioms Checker.face
#print axioms Checker.sextic
#print axioms Checker.sexticSign
#print axioms Checker.equalSplit
#print axioms Checker.threshold
#print axioms Checker.share
#print axioms Checker.noConversion6
#print axioms Checker.soft6
#print axioms Checker.emission6
#print axioms Checker.closePair
#print axioms Checker.closeEmission
#print axioms Checker.pairOpen
#print axioms Checker.emissionOpen
#print axioms Checker.closure
#print axioms Checker.hankel
#print axioms Checker.atom
#print axioms Checker.spectralWeight
#print axioms Checker.width
#print axioms Checker.contact
#print axioms Checker.edge
#print axioms Checker.shell4
#print axioms Checker.time
#print axioms Checker.ruler
#print axioms Checker.fisher
#print axioms Checker.cubicHarmonic
#print axioms Checker.staticD4
#print axioms Checker.walkRank
#print axioms Checker.determinant
#print axioms Checker.longitudinal
#print axioms Checker.combine
#print axioms Checker.logSlope
