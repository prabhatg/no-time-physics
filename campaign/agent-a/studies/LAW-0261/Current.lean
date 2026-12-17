import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Current
-- a and b are light and heavy Fermi occupations. z = exp(E/T).
theorem kms (a b z : ℝ) (h : a*(1-b) = z*b*(1-a)) :
    a-b = (z-1)*b*(1-a) := by linear_combination h

theorem loss (a b n t : ℝ) (h : (a-b)*t=b*(1-a)) :
    (1+n)*b*(1-a)-n*a*(1-b)=(a-b)*(t-n) := by
  linear_combination -h

theorem bose (a b n t : ℝ) (h : (1+a+b)*t=a*b) :
    (1+n)*a*b-n*(1+a)*(1+b)=(1+a+b)*(t-n) := by
  linear_combination -h

theorem boost (u p E r c : ℝ) (h : E^2-p^2=1) (d : r^2=u^2-4*c^2) :
    (E*u-p*r)^2-(E*r-p*u)^2=4*c^2 := by
  linear_combination (u^2-r^2)*h - d

theorem density (a b c d : ℝ) (h : 0≤a-b) (i : 0≤a+b)
    (j : 0≤c-d) (k : 0≤c+d) : 0≤a*c-b*d := by
  nlinarith [mul_nonneg h k, mul_nonneg i j]

theorem spin (E p : ℝ) : 192*(1/2*(E/2)-1/2*(p/2))*p^2=48*(E-p)*p^2 := by ring

theorem current (k P x y z f g l r j t : ℝ) :
    (P-k*P*(x+y+z))+(k*P*x-f-l)+(k*P*y-g-r)+(k*P*z+l+r-j)+(f+g+j+t)
      = P+t := by ring

theorem hot (s u v j : ℝ) (h : 0≤s) (q : 0≤(u-v)*j) :
    0≤s*(u*j-v*j) := by
  apply mul_nonneg h
  linarith

theorem shell (a b : ℝ) : (1+a)*(1+b)-a*b=1+a+b := by ring

theorem shellGrowth (n L g : ℝ) (h : 0≤n) (q : g≤2*L) :
    L ≤ L*(1+2*n)-g*n := by nlinarith

theorem bins (u v w d : ℝ) :
    (u+d)+(v-2*d)+(w+d)=u+v+w ∧
    (u+d)+2*(v-2*d)+3*(w+d)=u+2*v+3*w := by constructor <;> ring

theorem sameBins (v d : ℝ) (h : d ≠ 0) :
    1+2*(v-2*d) ≠ 1+2*v := by intro e; apply h; linarith

theorem cap (C r w a d : ℝ) (p : 0≤w) (q : 0≤a)
    (c : 2677/100000 ≤ C) (h : d=C*r^4+a*w) : 2677/100000*r^4 ≤ d := by
  rw [h]
  nlinarith [mul_nonneg (sub_nonneg.mpr c) (show 0 ≤ r^4 by positivity), mul_nonneg q p]

theorem ratioScale (v w u b : ℝ) (h : w=b*v) : u*w=b*(u*v) := by rw [h]; ring

theorem nullClock (t l c a b k : ℝ) (q : c*t=l) (r : k*a=b*c) :
    k*(a*t)=b*l := by rw [← mul_assoc, r, mul_assoc, q]

theorem spatialWork (x y u v : ℝ) :
    (x-y)*u+(y-x)*v=(x-y)*(u-v) := by ring

theorem covariant (f g a b x : ℝ) (h : f=a*x) (k : g=b*x) :
    b*f=a*g := by rw [h,k];ring

theorem shellRatio (p m f : ℝ) :
    64*p^2*m^3*(m^2*f^2) = p/16*(32*p*f^2*32*m^5) := by ring

end Current
#print axioms Current.kms
#print axioms Current.loss
#print axioms Current.bose
#print axioms Current.boost
#print axioms Current.density
#print axioms Current.spin
#print axioms Current.current
#print axioms Current.hot
#print axioms Current.shell
#print axioms Current.shellGrowth
#print axioms Current.bins
#print axioms Current.sameBins
#print axioms Current.cap
#print axioms Current.ratioScale
#print axioms Current.nullClock
#print axioms Current.spatialWork
#print axioms Current.covariant
#print axioms Current.shellRatio
