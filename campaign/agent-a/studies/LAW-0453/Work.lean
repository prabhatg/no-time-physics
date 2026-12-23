import Mathlib

namespace L453

theorem budget (x y p : ℝ) (h : 0 < p) :
    x^2/p-2*x*y+p*y^2=(x-p*y)^2/p := by
  field_simp
  ring

theorem costBound (x y p : ℝ) (h : 0 < p) :
    2*x*y-p*y^2 ≤ x^2/p := by
  have u := div_nonneg (sq_nonneg (x-p*y)) h.le
  rw [← budget x y p h] at u
  linarith

theorem uniqueness (x y p : ℝ) (h : 0 < p)
    (eq : x^2/p-2*x*y+p*y^2=0) : x=p*y := by
  rw [budget x y p h] at eq
  have a := (div_eq_zero_iff.mp eq).resolve_right h.ne'
  nlinarith

theorem normalized (x y z s : ℝ) (h : x+y+z=s) (hs : 0 < s) :
    x/s + y/s + z/s = 1 := by
  rw [← add_div, ← add_div, h, div_self hs.ne']

theorem response (x s p : ℝ) (h : x=s*p) (hp : 0 < p) :
    x^2/p^2=s^2 := by
  rw [h, mul_pow, mul_div_cancel_right₀ _ (pow_ne_zero 2 hp.ne')]

theorem equalWedge (x y a b k : ℝ) (ha : x*a^2=k) (hb : y*b^2=k) :
    x*a^2=y*b^2 := ha.trans hb.symm

theorem necessity (x y a b u v : ℝ)
    (hx : 0 < x) (hy : 0 < y) (hs : x*u=y*v) (hg : x*a^2=y*b^2) :
    u*b^2=v*a^2 := by
  apply mul_left_cancel₀ hx.ne'
  linear_combination b^2*hs-v*hg

theorem topologicalShift (x y z s k : ℝ) (hs : x+y+z=s) :
    (x+k)+(y+k)+(z+k)=s+3*k := by linarith

theorem variance (a b c : ℝ) :
    (a+b+c)^2-(a^2+b^2+c^2)=2*(a*b+b*c+c*a) := by ring

theorem traceM (h w : ℝ) : (h+2*w)+(h-w)+(h-w)=3*h := by ring

theorem invariantM (h w : ℝ) :
    ((h+2*w)^2+2*(h-w)^2)/3=h^2+2*w^2 := by ring

theorem outside (h w : ℝ) (hw : h < w) : h-w < 0 := by linarith

theorem principal (h w : ℝ) (hw : h < w) :
    h+2*w+2*(w-h) > 3*h := by linarith

theorem conformalTest (x y a b : ℝ) (ha : x ≠ y) (hb : a ≠ b) :
    x*a+y*b ≠ x*b+y*a := by
  have h := mul_ne_zero (sub_ne_zero.mpr ha) (sub_ne_zero.mpr hb)
  intro e
  apply h
  linear_combination e

theorem tidalSlope (q w h : ℝ) (hw : h^2 < w^2)
    (he : q*(h^2+2*w^2)= -3*w^2) : q < -1 := by
  by_contra! bad
  nlinarith [mul_nonneg (show 0 ≤ q+1 by linarith) (show 0 ≤ h^2+2*w^2 by positivity)]

theorem turn (q y v : ℝ) (hq : q < -1) (hy : y < 1) (hv : v < 1) :
    0 < (1+q)*v-q-y := by
  nlinarith [mul_pos_of_neg_of_neg (show 1+q < 0 by linarith) (show v-1 < 0 by linarith)]

theorem circular (q y v : ℝ) (hq : q < -1) (hy : y < 1)
    (he : (1+q)*v=q+y) : 1 < v := by
  by_contra! h
  nlinarith [mul_nonneg_of_nonpos_of_nonpos (show 1+q ≤ 0 by linarith) (show v-1 ≤ 0 by linarith)]

theorem sharedClock (r s q y : ℝ) (hr : 0 < r) (hs : 0 < s)
    (ha : r*s=q+y) : 0 < q+y := by rw [← ha]; exact mul_pos hr hs

theorem exponent (a y : ℝ) (h : 0 < -3*a/2+y) : a < 2*y/3 := by linarith

theorem harmonic (x a b : ℝ) (h : x=a+b) :
    x^2-a^2-b^2=2*a*b := by rw [h]; ring

theorem optimum (u : ℝ) (h : 0 < u) (k : u < 1) :
    4/u+4/(1-u)-16=4*(2*u-1)^2/(u*(1-u)) := by
  have g : 0 < 1-u := by linarith
  field_simp
  ring

theorem fourth (x : ℝ) :
    ((x-1/3)^2+2*((1-x)/2-1/3)^2)^2=9/4*(x-1/3)^4 := by ring

theorem margin (x d : ℝ) (hx : x < 454/1000) (hd : |d| ≤ 5/1000) :
    18/1000 < (1/2-x)/2-d := by
  linarith [(abs_le.mp hd).2]

theorem commutator (s c : ℝ) (h : c^2+s^2=1) :
    (c^2+s^2)^2-2*s^4=1-2*s^4 := by rw [h]; ring

theorem volume (x y a b : ℝ) (h : x*y=1) :
    (a*x)*(b*y)=a*b := by linear_combination a*b*h

theorem contact (a b c : ℝ) (h : a ≠ b) (k : c ≠ 0) :
    a*c ≠ b*c := by exact fun e => h (mul_right_cancel₀ k e)

end L453
#print axioms L453.budget
#print axioms L453.costBound
#print axioms L453.uniqueness
#print axioms L453.normalized
#print axioms L453.response
#print axioms L453.equalWedge
#print axioms L453.necessity
#print axioms L453.topologicalShift
#print axioms L453.variance
#print axioms L453.traceM
#print axioms L453.invariantM
#print axioms L453.outside
#print axioms L453.principal
#print axioms L453.conformalTest
#print axioms L453.tidalSlope
#print axioms L453.turn
#print axioms L453.circular
#print axioms L453.sharedClock
#print axioms L453.exponent
#print axioms L453.harmonic
#print axioms L453.optimum
#print axioms L453.fourth
#print axioms L453.margin
#print axioms L453.commutator
#print axioms L453.volume
#print axioms L453.contact

theorem L453.weylTrace (x y z l : ℝ) (h : x+y+z=l) :
    (x-l/3)+(y-l/3)+(z-l/3)=0 := by linarith

theorem L453.ricciTrace (r t k l : ℝ) (h : -r+4*l=k*t) :
    r=4*l-k*t := by linarith

theorem L453.polarizations (x y z u v w : ℝ)
    (hu : u=0) (hv : v=0) (hw : w=0) (ht : x+y+w=0) :
    (x,y,z,u,v,w)=(x,-x,z,0,0,0) := by
  have hy : y= -x := by linarith
  rw [hu,hv,hw,hy]

#print axioms L453.weylTrace
#print axioms L453.ricciTrace
#print axioms L453.polarizations
