import Mathlib

namespace L455

theorem neutral (a b : ℝ) : (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring

theorem minimum (x y : ℝ) (hx : x>0) (hy : y>0) :
    (y^3/(2*x)+x^2/4)-3*y^2/4 = (x-y)^2*(x+2*y)/(4*x) := by
  have h : x ≠ 0 := ne_of_gt hx
  field_simp
  ring

theorem rigid (x y : ℝ) (hx : x>0) (hy : y>0)
    (he : (x-y)^2*(x+2*y)=0) : x=y := by
  have h : x+2*y ≠ 0 := by linarith
  have h' := (mul_eq_zero.mp he).resolve_right h
  nlinarith

theorem induced (a b k s : ℝ) (ha : a=k*s) (hb : b=k*s^2) :
    a^2=k*b := by rw [ha,hb]; ring

theorem spinShift (q m x : ℝ) :
    q+6*x+6*(m-x)=q+6*m := by ring

theorem offset (a b c : ℝ) : (a+6*b)-(a+6*c)=6*(b-c) := by ring

theorem anomalyFree (a b : ℝ) (h : 3*a+3*b=0) : b= -a := by linarith

theorem parity (k x : ℝ) (h : k*x=k*(-x)) (hx : x ≠ 0) : k=0 := by
  exact (mul_eq_zero.mp (show k*x=0 by linarith)).resolve_right hx

theorem dense (w r : ℝ) (h : 2*w>r) : 3*w/4+r/2>7*r/8 := by linarith

theorem recoil (x k u a h t r : ℝ) (he : (x+k)*u=a*(h*t-r))
    (hg : r=x*t) : (x+k)*u=a*(h-x)*t := by rw [he,hg]; ring

theorem susceptibility (k c b g a h : ℝ) (hs : g=k+2*b)
    (hc : c*g=k) (ha : a*h=b) : g*(1-c)=2*a*h := by
  linear_combination hs-hc-2*ha

theorem roots (x d a z : ℝ) :
    (x-4-z)*(x+d-z)-4*a*(1+z) =
    z^2-(2*x+d-4+4*a)*z+((x-4)*(x+d)-4*a) := by ring

theorem stable (x d a : ℝ) (hx : 8 ≤ x) (hd : 0 ≤ d)
    (ha : a<8+d) : 0 < (x-4)*(x+d)-4*a := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) hd, sq_nonneg (x-8)]

theorem response (x d a u v r : ℝ)
    (hp : r=(x-4)*v-2*u) (hf : (x+d)*u=a*(2*v-r)) :
    (x+d-2*a)*u=a*(6-x)*v := by
  linear_combination hf-a*hp

theorem normalized (x d a u v : ℝ)
    (h : (x+d-2*a)*u=a*(6-x)*v) :
    (x+d+a*(x-8))*u=a*(6-x)*(v-u) := by
  linear_combination h

theorem negative (x d a b : ℝ) (hx : 8 ≤ x) (hd : 0 ≤ d) (ha : a>0)
    (h : (x+d+a*(x-8))*b=a*(6-x)) : b<0 := by
  have hp : 0 < x+d+a*(x-8) := by
    nlinarith [mul_nonneg ha.le (sub_nonneg.mpr hx)]
  by_contra! hb
  have hn := mul_neg_of_pos_of_neg ha (show 6-x<0 by linarith)
  exact (not_lt_of_ge (mul_nonneg hp.le hb)) (h.symm ▸ hn : (x+d+a*(x-8))*b < 0)

theorem slip (u v k g : ℝ) (hk : 2*k*(v-u)=u) (hg : g*(v-u)=v+u)
    (h : v-u ≠ 0) : g-1=4*k := by
  apply mul_right_cancel₀ h
  linear_combination hg-2*hk

theorem normalizedSlope (a b k : ℝ)
    (h : (1+a)*b= -a) (hb : b=2*k) : 2*(1+a)*k= -a := by
  rw [hb] at h
  linear_combination h

theorem pinning (k a m t f : ℝ) (hk : k*f=36*t) (ha : a*f=2*m) :
    k*m=18*t*a := by linear_combination (a/2)*hk-(k/2)*ha

theorem diagonal (b a : ℝ) : (b+a)^2+(b-a)^2=2*b^2+2*a^2 := by ring

theorem cadence (x y z : ℝ) : (x+y+z)-(x-y+z)=2*y := by ring

theorem decision (s b : ℝ) (hs : s ≤ 65/100) (hb : b ≤ 25/100) :
    396/100 - 2*b > (258/100+250/100)*s := by linarith

end L455
#print axioms L455.neutral
#print axioms L455.minimum
#print axioms L455.rigid
#print axioms L455.induced
#print axioms L455.spinShift
#print axioms L455.offset
#print axioms L455.anomalyFree
#print axioms L455.parity
#print axioms L455.dense
#print axioms L455.recoil
#print axioms L455.susceptibility
#print axioms L455.roots
#print axioms L455.stable
#print axioms L455.response
#print axioms L455.normalized
#print axioms L455.negative
#print axioms L455.slip
#print axioms L455.normalizedSlope
#print axioms L455.pinning
#print axioms L455.diagonal
#print axioms L455.cadence
#print axioms L455.decision
