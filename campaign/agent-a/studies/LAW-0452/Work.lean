import Mathlib

namespace L452

theorem complementary (a b c d : ℝ) :
    (a*b)*(c*d)=(a*c)*(b*d) ∧ (a*c)*(b*d)=(a*d)*(b*c) := by
  constructor <;> ring

theorem interval (a b c : ℝ) :
    (a*b)*(a*c)=a^2*(b*c) := by ring

theorem uniqueScale (x y a : ℝ) (hx : 0<x) (hy : 0<y) (ha : 0<a)
    (h : x^2*a=y^2*a) : x=y := by
  have h2 := mul_right_cancel₀ ha.ne' h
  nlinarith

theorem contracted (u : ℝ) (h : u+3*u=0) : u=0 := by linarith

theorem torsion (t u : ℝ) (h : t+u=0) (z : u=0) : t=0 := by linarith

theorem connection (a b c d e f : ℝ)
    (p : a= -b) (q : b=c) (r : c= -d) (s : d=e) (t : e= -f) (u : f=a) :
    a=0 := by linarith

theorem exchange (x y : ℝ) :
    x^2+y^2=y^2+x^2 ∧ 2*x*y=2*y*x ∧ y^2-x^2= -(x^2-y^2) := by
  refine ⟨?_,?_,?_⟩ <;> ring

theorem circulation (x y : ℝ) :
    (x^2+y^2)^2-(2*x*y)^2=(x^2-y^2)^2 := by ring

theorem current (l k b c t : ℝ) :
    2*(l*k-2*(l*b/2)*(k*c/2)*t-l*k/2)=l*k*(1-b*c*t) := by ring

theorem reflection (a b c d e f u v w : ℝ)
    (h : u^2+v^2+w^2=1) :
    let r := d*u+e*v+f*w
    (a+d-2*r*u)^2+(b+e-2*r*v)^2+(c+f-2*r*w)^2 =
      a^2+b^2+c^2+d^2+e^2+f^2+2*(a*d+b*e+c*f)-4*(a*u+b*v+c*w)*r := by
  dsimp
  linear_combination 4*(d*u+e*v+f*w)^2*h

theorem chord (t q r : ℝ) :
    1-t+2*(t-q*r)=1+t-2*q*r := by ring

theorem integrated (i l p : ℝ) (hp : 0 ≤ p)
    (h : i+2*(-1-1)*l=p) : 4*l ≤ i := by linarith

theorem mixture (x y b : ℝ) (hx : 0≤x) (hy : 0≤y) (hb : b^2≤1) :
    0 ≤ (1-b^2)*x+b^2*y :=
  add_nonneg (mul_nonneg (sub_nonneg.mpr hb) hx) (mul_nonneg (sq_nonneg b) hy)

theorem thinLow (m h : ℝ) (hm : 4 ≤ m) (hh : 4/3 ≤ h) :
    0 < (m-1/4)*h-3*m/4-(h-1)/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr hh)]

theorem thinHigh (m h : ℝ) (hm : 4 ≤ m) (hh : 4/3 ≤ h) :
    0 < (2*m-1)*h-m := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr hh)]

theorem split (b : ℝ) :
    2+10*b^2/3-(11/6+7*b^2/2)=(1-b^2)/6 := by ring

theorem rigidity : (16:ℝ)/3-4*3^2/6 < 0 := by norm_num

theorem gyro (w b m g c : ℝ) (eq : w^2+b*m*w+2*g*c=0) :
    (2*w+b*m)^2=(b*m)^2-8*g*c := by
  linear_combination 4*eq

theorem ratio : ((17:ℝ)*(23/15)-9-((9-1/4)*(23/15)-27/4))/(10/3)=78/25 := by
  norm_num

theorem margin (b : ℝ) (h : |b| ≤ 3/10) :
    6 < (16-78/25)/2-b := by
  linarith [(abs_le.mp h).2]

theorem isotropy (x y : ℝ) :
    (x^2-2*x*(x/3)+(x^2+2*y)/15)/4=(6*x^2+2*y)/60 := by ring

theorem moduli (a b l m : ℝ) (hl : 60*l=6*a) (hm : 60*m=a)
    (hb : b=l+2*m) : b=8*m := by linarith

theorem contact (k u p l m : ℝ) (hk : k ≠ 0)
    (h : (l+2*m)*k^2*u=k*p) : (l+2*m)*(k*u)=p := by
  apply mul_left_cancel₀ hk
  linear_combination h

theorem compatible (x y z k : ℝ) :
    (0*x-0*y,0*x+0*y,k*x,k*y,2*k*z)=(0,0,k*x,k*y,2*k*z) := by simp

theorem tt (x y z a b c : ℝ)
    (ha : a=0) (hb : b=0) (hc : c=0) (ht : x+y+c=0) :
    (x,y,z,a,b,c)=(x,-x,z,0,0,0) := by
  have hy : y= -x := by linarith
  rw [ha,hb,hc,hy]

theorem separation (x y d : ℝ) (hx : x^2=8) (hy : y^2=3)
    (hp : 0<x) (hq : 0<y) (hd : |d| ≤ 1/10) :
    (x-y)/2-d > 2/5 := by
  have u : 14/5 < x := by nlinarith
  have v : y < 9/5 := by nlinarith
  linarith [(abs_le.mp hd).2]

end L452
#print axioms L452.complementary
#print axioms L452.interval
#print axioms L452.uniqueScale
#print axioms L452.contracted
#print axioms L452.torsion
#print axioms L452.connection
#print axioms L452.exchange
#print axioms L452.circulation
#print axioms L452.current
#print axioms L452.reflection
#print axioms L452.chord
#print axioms L452.integrated
#print axioms L452.mixture
#print axioms L452.thinLow
#print axioms L452.thinHigh
#print axioms L452.split
#print axioms L452.rigidity
#print axioms L452.gyro
#print axioms L452.ratio
#print axioms L452.margin
#print axioms L452.isotropy
#print axioms L452.moduli
#print axioms L452.contact
#print axioms L452.compatible
#print axioms L452.tt
#print axioms L452.separation
