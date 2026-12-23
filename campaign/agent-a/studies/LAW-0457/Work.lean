import Mathlib
namespace L457

theorem mixed (e l p : ℝ) (h : e^2=l^2+p^2) :
    (l-e)*(-l-e)-p^2=0 := by nlinarith

theorem scalar (a b u v : ℝ) :
    (a*u-b*v)^2-(a*v-b*u)^2=(a^2-b^2)*(u^2-v^2) := by ring

theorem radial (r g f m l dg df : ℝ)
    (hg : r*dg=g+r*(m+l)*f) (hf : r*df= -f+r*(m-l)*g) :
    r*(2*g*dg-2*f*df)=2*(g^2+f^2)+4*l*r*g*f := by
  linear_combination 2*g*hg - 2*f*hf

theorem moment (l b i p k : ℝ) (hi : -b=2+4*l*i) (hk : 3*k= -2*p*i) :
    6*l*k=p*(2+b) := by
  linear_combination 2*l*hk+p*hi

theorem magnetic (l b i u : ℝ) (hi : -b=2+4*l*i) (hu : 3*u= -2*l*i) :
    6*u=2+b := by linear_combination 2*hu+hi

theorem spin (b s u : ℝ) (hs : 3*s=1+2*b) (hu : 6*u=2+b) :
    4*u=1+s := by linarith

theorem lock (l b k : ℝ) (h : 6*l*k=l*(2+b)) (hl : l>0) :
    6*k=2+b := by
  exact mul_left_cancel₀ hl.ne' (show l*(6*k)=l*(2+b) by linarith)

theorem nonzero (k b : ℝ) (hb : -1≤b) (h : 6*k=2+b) : 1≤6*k := by linarith

theorem cubic (l b n i : ℝ) (h : -3*b=2*n+4*l*i) :
    -4*l*i=2*n+3*b := by linarith

theorem step (z : ℝ) :
    1+(z+3*z^2)/2-(1+z/2+7*z^2/8)=5*z^2/8 := by ring

theorem stress (w e t : ℝ) (h : 2*w*e=1) (ht : t=e+w) :
    2*e*t=2*e^2+1 := by linear_combination 2*e*ht + h

theorem escape (x e t m : ℝ) (h : e^2=1+x^2) (ht : 2*e*t=2*e^2+1) :
    4*e^2*(m^2+x^2-t^2)=4*e^2*(m^2-2)-1 := by
  linear_combination -4*e^2*h - (2*e*t+2*e^2+1)*ht

theorem holder (k e t z : ℝ) (h : e*z= -k) :
    k+t*z=(t-e)*z := by linarith

theorem centered (k t z : ℝ) (h : t*z= -k) : k+t*z=0 := by linarith

theorem support (e t k z : ℝ) (h : e*z= -k) (hr : 4*t=5*e) :
    4*(k+t*z)= -k := by linear_combination 5*h + z*hr

theorem recoil (z d e t k : ℝ) (h : e*z= -k) (he : t*d= -k) :
    t*(z-d)= (t-e)*z := by linarith

theorem cp (m p : ℝ) : m*m-p*(-p)=m^2+p^2 := by ring

theorem detImag (m p : ℝ) : m*(-p)+p*m=0 := by ring

theorem gapPositive (m p : ℝ) (hp : p≠0) : m^2+p^2>0 := by
  nlinarith [sq_nonneg m, sq_pos_of_ne_zero hp]

theorem partner (d k g : ℝ) :
    d^2+(g*k)^2=d^2+((-g)*k)^2 := by ring

theorem clock (e a l p : ℝ) (h : e^2=l^2+p^2)
    (ha : a^2=4*l^2+p^2) (hp : p=l) : 2*a^2=5*e^2 := by
  subst p
  linarith

theorem rescale (e t a : ℝ) (ha : a≠0) : (e/a)*(a*t)=e*t := by
  field_simp <;> ring

theorem rival (d x y : ℝ) (h : x+d=y+d) : x=y := by linarith

theorem odd (p x : ℝ) : ((p+x)-(-p+x))/2=p := by ring

theorem winding (n q f w j : ℝ) (hq : q=w*f^2) (hj : j=n*w*f^2) : j=n*q := by rw [hq,hj]; ring

theorem traces (u : ℝ) : 3*u^3+3*(-u)^3+u^3+(-u)^3=0 ∧ 4*u-u-3*u=0 ∧ 2*u^2-(-u)^2-(-u)^2=0 := by
  constructor
  · ring
  constructor <;> ring

theorem decision (d b s : ℝ) (hd : 1≤d) (hb : b≤1/10) (hs : s≤1/10) :
    (258/100+269/100)*s+2*b<d := by linarith

end L457
#print axioms L457.mixed
#print axioms L457.scalar
#print axioms L457.radial
#print axioms L457.moment
#print axioms L457.magnetic
#print axioms L457.spin
#print axioms L457.lock
#print axioms L457.nonzero
#print axioms L457.cubic
#print axioms L457.step
#print axioms L457.stress
#print axioms L457.escape
#print axioms L457.holder
#print axioms L457.centered
#print axioms L457.support
#print axioms L457.recoil
#print axioms L457.cp
#print axioms L457.detImag
#print axioms L457.gapPositive
#print axioms L457.partner
#print axioms L457.clock
#print axioms L457.rescale
#print axioms L457.rival
#print axioms L457.odd
#print axioms L457.winding
#print axioms L457.traces
#print axioms L457.decision
