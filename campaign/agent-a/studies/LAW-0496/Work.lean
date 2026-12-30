import Mathlib
namespace L496
variable (p q r t a b c d x y z u v w f h k : ℝ)

theorem momentum : p+q+(r-q)=p+r := by ring
theorem work : a*((p+q)^2-p^2) + b*((r-q)^2-r^2) =
    2*q*(a*p-b*r)+(a+b)*q^2 := by ring
theorem coast : (p+q)*t+(p-q)*t=2*p*t := by ring
theorem loop : (a*(p+q)^2+b*(r-q)^2)+(a*(p-q)^2+b*(r+q)^2)-
    2*(a*p^2+b*r^2) = 2*(a+b)*q^2 := by ring
theorem peak : (2*a*(p+q)-2*b*(r-q))*t-(2*a*p-2*b*r)*t =
    2*(a+b)*q*t := by ring
theorem scale (h : a*t=b*u) : a*q^2*t=b*q^2*u := by
  linear_combination q^2*h
theorem recoil4 : (p+q)^4+(p-q)^4-2*p^4=12*p^2*q^2+2*q^4 := by ring
theorem energyLift : a+(w+p-a)=p+w := by ring
theorem battery : w+p-a+a-b+b-p=w := by ring
theorem interior : (p+1)*(p+1-d)+(p-1)*(p-1-d)-2*p*(p-d)=2 := by ring
theorem seam : (d-1)*(d-1-d)+1*(1-d)=2-2*d := by ring
theorem determinant : (d-1)*p-(d-1)*p=0 := by ring
theorem trace_obstruction (hd : 0 < d) (ht : d*x= -d*p) : x= -p := by
  apply mul_left_cancel₀ (ne_of_gt hd)
  rw [ht]; ring
theorem mixture (hc : x^2+y^2=1) :
    ((1-w)+w*x)^2+(w*y)^2=1-2*w*(1-w)*(1-x) := by
  linear_combination w^2*hc
theorem variance (hc : x^2+y^2=1) :
    (x-u)^2+(y-v)^2=1-2*(x*u+y*v)+u^2+v^2 := by
  linear_combination hc
theorem score (hs : u^2+v^2 ≤ f*(1-x^2-y^2))
    (hx : u^2+v^2=t^2+(x^2+y^2)*q^2) :
    (x^2+y^2)*(q^2+f) ≤ f := by nlinarith [sq_nonneg t]
theorem chord (hs : x^2+y^2 ≤ 1) :
    1-q^2*(1-v^2)+(q^2+q^4*v^2)*(y-v)^2 ≤
    (1-q^2*v*(y-v)+q*x)*(1-q^2*v*(y-v)-q*x) := by
  linear_combination q^2*hs
theorem perfect (hf : 0 < f) (he : f*x=f*y) : x=y :=
  mul_left_cancel₀ (ne_of_gt hf) he
theorem herald : (f-p*x*c)^2+(p*x)^2*(1-c^2) =
    (p*x-f*c)^2+f^2*(1-c^2) := by ring
theorem threshold : (1-p)^2-((p-f*c)^2+f^2*(1-c^2)) =
    1-f^2-2*p*(1-f*c) := by ring
theorem walk (hm : a^2+b^2=1) (hk : x^2+y^2=1) :
    (a*y)^2+(b*x)^2+(b*y)^2=1-(a*x)^2 := by
  linear_combination (x^2+y^2)*hm+hk
theorem gap (hm : a^2+b^2=1) (hk : x^2+y^2=1) :
    (b*x)^2+y^2=1-(a*x)^2 := by
  linear_combination x^2*hm+hk
theorem ratio (hp : p*(1-v)=h*x) (hr : r*(1+v)=h*y) :
    p*r*(1-v^2)=h^2*x*y := by
  linear_combination r*(1+v)*hp+h*x*hr
theorem doppler (hp : p*(1-v)=h*x) (hr : r*(1+v)=h*y) :
    v*(p*y+r*x)=p*y-r*x := by
  linear_combination -y*hp+x*hr
theorem suppression (hv : h^2+v^2*(1+t^2)=1) :
    h^2=(1-v^2)-v^2*t^2 := by linear_combination hv
theorem massContrast : (a+b-c-d)-(p+b-r-d)=a-c-p+r := by ring
theorem atanOrder (h1 : 0 < a) (h2 : 0 < b) (he : x*b < y*a) :
    x/a < y/b := (div_lt_div_iff₀ h1 h2).mpr he
theorem common : a*p^2+b*q^2+c*(p+q)^2-(a+c)*p^2-(b+c)*q^2 = 2*c*p*q := by ring
theorem lag1 : (t-x)-x+(t-x)=2*t-3*x := by ring
theorem nullLag : 2*t-3*(2*t/3)=0 := by ring
theorem lag2 : -(2*t-x)=x-2*t := by ring
theorem noPrivate (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    c^2 < (a+c)*(b+c) := by nlinarith [mul_pos ha hb, mul_pos ha hc, mul_pos hb hc]
theorem transfer (ha : 0 < a) (hb : 0 < b)
    (he : a*c=b*d) : c/b=d/a := by
  apply (div_eq_div_iff (ne_of_gt hb) (ne_of_gt ha)).mpr
  linear_combination he
theorem mobile (he : 1-v^2=x^2) : x^2*h=h*(1-v^2) := by rw [he]; ring
theorem positiveGram (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    0 ≤ a*p^2+b*q^2+c*(p+q)^2 := by positivity
theorem rigidity (ht : 0 < t) (he : t*(x+z-2*y)=t*k) : z-y=y-x+k := by
  have eq := mul_left_cancel₀ (ne_of_gt ht) he
  linarith
theorem finiteNotch :
    (a-2*b+c)+2*(c-b-d+c)+(e-2*d+c) =
    (a+e-2*c)-4*(b+d-2*c) := by ring
theorem quarticNotch : (p+2*q)^4+(p-2*q)^4-4*(p+q)^4-4*(p-q)^4+6*p^4 =
    24*q^4 := by ring
theorem sodiumTransfer (hr : a+2*b=2*b*r) :
    a-4*b=2*b*(r-3) := by linear_combination hr
theorem adjointNotch (hn : a+e-2*c=4*(b+d-2*c)) :
    (a-2*b+c)+2*(c-b-d+c)+(e-2*d+c)=0 := by linear_combination hn
end L496

#print axioms L496.momentum
#print axioms L496.work
#print axioms L496.coast
#print axioms L496.loop
#print axioms L496.peak
#print axioms L496.scale
#print axioms L496.recoil4
#print axioms L496.energyLift
#print axioms L496.battery
#print axioms L496.interior
#print axioms L496.seam
#print axioms L496.determinant
#print axioms L496.trace_obstruction
#print axioms L496.mixture
#print axioms L496.variance
#print axioms L496.score
#print axioms L496.chord
#print axioms L496.perfect
#print axioms L496.herald
#print axioms L496.threshold
#print axioms L496.walk
#print axioms L496.gap
#print axioms L496.ratio
#print axioms L496.doppler
#print axioms L496.suppression
#print axioms L496.massContrast
#print axioms L496.atanOrder
#print axioms L496.common
#print axioms L496.lag1
#print axioms L496.nullLag
#print axioms L496.lag2
#print axioms L496.noPrivate
#print axioms L496.transfer
#print axioms L496.mobile
#print axioms L496.positiveGram
#print axioms L496.rigidity
#print axioms L496.finiteNotch
#print axioms L496.quarticNotch
#print axioms L496.sodiumTransfer
#print axioms L496.adjointNotch
