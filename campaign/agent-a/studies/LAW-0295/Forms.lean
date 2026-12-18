import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Forms

theorem pair (s c : ℝ) (h : s^2+c^2=1) :
    s^2+(1-c)^2=2*(1-c) := by linarith

theorem gram (r x y z w : ℝ) :
    (1-r)*(x^2+y^2+z^2+w^2)+r*(x+y+z+w)^2 =
    x^2+y^2+z^2+w^2+2*r*(x*y+x*z+x*w+y*z+y*w+z*w) := by ring

theorem gramPositive (r u t : ℝ) (hu : 0<u) (hr : 0≤r) (hb : r<1) :
    0<(1-r)*u+r*t^2 := by
  have := sub_pos.mpr hb
  positivity

theorem tilt (x y z m r : ℝ)
    (h : m^2+2*(x-y)+r*((x-y)^2-z-y^2)=0) :
    2*(1+r*x)*(y-x)=m^2-r*(x^2+z) := by linarith

theorem lower (x y z r : ℝ) (hx : 0<x) (hz : 0≤z) (hr : 0<r)
    (h : 2*(1+r*x)*(y-x)= -r*(x^2+z)) : y<x := by
  have h1 : 0<2*(1+r*x) := by positivity
  have h2 : 0<r*(x^2+z) := by positivity
  by_contra! he
  nlinarith [mul_nonneg h1.le (sub_nonneg.mpr he)]

theorem gap (rho x y : ℝ) :
    (1+rho)*(x+y)+4*rho^2=(x+y)+rho*x+rho*y+4*rho^2 := by ring

theorem canonical (r w rho : ℝ) (hr : 0≤r) (hw : 0≤w) (hp : 0<1+rho*(1+3*r)) :
    0<1+rho*(1+3*r)+r*w := by nlinarith

theorem sandwich {V : Type} (K : V → V → ℝ) (A : V → V)
    (h : ∀ y, 0≤K y y) (x : V) : 0≤K (A x) (A x) := h _

theorem nambu (s x y : ℝ) :
    (1+s^2)*x^2+2*s*x*y+y^2=x^2+(s*x+y)^2 := by ring

theorem reciprocal (s : ℝ) : (1+s^2)*1-s*s=1 := by ring

theorem trace (s t : ℝ) (h : 0<t) (e : t^2-(2+s^2)*t+1=0) :
    t+1/t=2+s^2 := by
  field_simp
  nlinarith

theorem ghost (x : ℝ) (hx : 0<x) (h : x<1) :
    0<2*x*(1+x)^2+4*x^2*(1+x) ∧ 0<2*x*(1-x)+x^2 := by
  constructor
  · positivity
  · have := sub_pos.mpr h
    positivity

theorem spectralTest (u v w a b : ℝ) (hw : w<0) (ha : a≠b) (h : v=u*a+w*b)
    (t : ℝ) (ht : t=u*a^2+w*b^2) :
    t-2*a*v+a^2*(u+w)<0 := by
  rw [h,ht]
  nlinarith only [mul_neg_of_neg_of_pos hw (sq_pos_of_ne_zero (sub_ne_zero.mpr ha))]

theorem rhoShift (i : ℝ) : i/2+i/4=3*i/4 := by ring
theorem longitudinal (i : ℝ) : i/8-i/8=0 := by ring

theorem fermionIBP (B S D : ℝ) (h : 6*D=B-S) :
    2*B-8*D=2*B/3+4*S/3 := by linarith

theorem photonIBP (B S D Q : ℝ) (h : 8*D=B-S) (j : 10*Q=3*D) :
    32*(B-S-12*D+16*Q)=16*(B-S)/5 := by linarith

theorem shiftSign (a b : ℝ) (ha : 0<a) (h : a<b) : 0<1/a^5-1/b^5 := by
  have hb : 0<b := by linarith
  exact sub_pos.mpr (one_div_lt_one_div_of_lt (by positivity) (pow_lt_pow_left₀ h ha.le (by decide)))

theorem pairSign (a b c : ℝ) (ha : 0<a) (h : a<b) (hc : 0<c) :
    -c*(1/a^5-1/b^5)<0 :=
  mul_neg_of_neg_of_pos (neg_neg_of_pos hc) (shiftSign a b ha h)

theorem mismatch (f g : ℝ) (hf : 0<f) (hg : g<0) : 0<f-g := by linarith

theorem noCopies (f g n : ℝ) (hf : 0<f) (hg : g<0) (hn : 0≤n) : f≠n*g := by
  have := mul_nonpos_of_nonneg_of_nonpos hn hg.le
  linarith

theorem twoScale (a b c d r e : ℝ) (h1 : a<b) (h2 : d<c) (he : 0<e)
    (h : e*(a-c)-r/2=0) : 0<e*(b-d)-r/2 := by
  nlinarith [mul_pos he (show 0<(b-d)-(a-c) by linarith)]

theorem logDifference : (2:ℝ)/3-(-4/15)=14/15 := by norm_num

theorem hardPhoton (a b y : ℝ) :
    y*(b*(1-y)^2-a*(1+y+y^2))=y*((b-a)*(1+y^2)-(2*b+a)*y) := by ring

theorem conversion (a b u : ℝ) (ha : 0<a) (hb : a≤b) (hu : 0<u) :
    u*(a*(1-3*u)-b)<0 := by
  apply mul_neg_of_pos_of_neg hu
  nlinarith

theorem axis (u v w : ℝ) (h : u+v+w=1) : 1≤3*(u^2+v^2+w^2) := by
  nlinarith [sq_nonneg (u-v),sq_nonneg (v-w),sq_nonneg (w-u),
      congrArg (fun z : ℝ => z^2) h]

theorem time (f t : ℝ) : (2*f)*(t/2)=f*t := by ring
theorem length (q x : ℝ) : (2*q)*(x/2)=q*x := by ring

theorem rankBudget (n r x y z : ℕ) (h : x+y+z≤n)
    (a : r≤x) (b : r≤y) (c : r≤z) : 3*r≤n := by omega

theorem involution (a b x y : ℝ) (h : a^2+b^2=1) :
    (a*x+b*y)^2+(b*x-a*y)^2=x^2+y^2 := by
  linear_combination (x^2+y^2)*h

theorem flatLeak (c : ℝ) (h : -1<c) :
    0<1/(4*(1+c)) := by
  have : 0<1+c := by linarith
  positivity

theorem shell (p k l j : ℝ) :
    3*(p+l-k)+2*p-(p+j-l)=4*p+4*l-3*k-j := by ring

theorem reduce (k l j w : ℝ) (h : j+k=2*l+4*w) :
    4*l-3*k-j=2*(l-k)-4*w := by linarith

theorem staticCorrection (c : ℝ) :
    -(9-15*c)/24=(5*c-3)/8 := by ring

theorem smear (c d : ℝ) (h : 3*c≠1) (k : d≠0) :
    (1:ℝ)/4+d*(3*c-1)/2≠1/4 := by
  have hm := mul_ne_zero k (sub_ne_zero.mpr h)
  intro ht
  apply hm
  linarith
end Forms
#print axioms Forms.pair
#print axioms Forms.gram
#print axioms Forms.gramPositive
#print axioms Forms.tilt
#print axioms Forms.lower
#print axioms Forms.gap
#print axioms Forms.canonical
#print axioms Forms.sandwich
#print axioms Forms.nambu
#print axioms Forms.reciprocal
#print axioms Forms.trace
#print axioms Forms.ghost
#print axioms Forms.spectralTest
#print axioms Forms.rhoShift
#print axioms Forms.longitudinal
#print axioms Forms.fermionIBP
#print axioms Forms.photonIBP
#print axioms Forms.shiftSign
#print axioms Forms.pairSign
#print axioms Forms.mismatch
#print axioms Forms.noCopies
#print axioms Forms.twoScale
#print axioms Forms.logDifference
#print axioms Forms.hardPhoton
#print axioms Forms.conversion
#print axioms Forms.axis
#print axioms Forms.time
#print axioms Forms.length
#print axioms Forms.rankBudget
#print axioms Forms.involution
#print axioms Forms.flatLeak
#print axioms Forms.shell
#print axioms Forms.reduce
#print axioms Forms.staticCorrection
#print axioms Forms.smear
