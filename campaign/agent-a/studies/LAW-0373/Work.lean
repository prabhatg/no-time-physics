import Mathlib
noncomputable section
namespace L373
def D (w z : ℝ) := 2-w + 2*z*(3*w-2)
def B (w z : ℝ) := 2*(1-w)-4*(1-w)^2*z
theorem delta (w z : ℝ) :
    (1-w)*D w z ^ 2 - B w z ^ 2 =
    (1-w)*w^2*(1+4*z+(16*w-12)*z^2) := by unfold D B; ring
theorem zmax (y : ℝ) : y*(1-y) ≤ 1/4 := by nlinarith [sq_nonneg (2*y-1)]
theorem shape (w z : ℝ) (hw : 0 ≤ w) (hz : 0 ≤ z) (hu : z ≤ 1/4) :
    1+z ≤ 1+4*z+(16*w-12)*z^2 := by
  nlinarith [mul_nonneg hz (sub_nonneg.mpr hu), mul_nonneg hw (sq_nonneg z)]
theorem strict (w z : ℝ) (h : 0<w) (k : w<1) (l : 0≤z) (r : z≤1/4) :
    B w z ^ 2 < (1-w)*D w z ^ 2 := by
  apply sub_pos.mp
  rw [delta]
  have a := shape w z h.le l r
  have b : 0 < 1+4*z+(16*w-12)*z^2 := by linarith
  exact mul_pos (mul_pos (sub_pos.mpr k) (pow_pos h 2)) b
theorem pole (x : ℝ) : 4*x*(1+x)^2-16*x^2=4*x*(1-x)^2 := by ring
theorem window :
    let F := fun x : ℝ => 2*x^2-8*x^3/3+x^4
    F (3/4)-F (1/4) = 11/48 := by norm_num
theorem remove (a b c h : ℝ) :
    (8*(a+b*h+c*h^2)-6*(a+b*(2*h)+c*(2*h)^2)+a+b*(4*h)+c*(4*h)^2)/3=a := by ring
theorem moments (a b c d m n p q : ℝ)
    (h : m=1) (j : n=0) (k : p=0) (l : q=0) :
    a*m+b*n+c*p+d*q=a := by rw [h,j,k,l]; ring
theorem contact (a b c z : ℝ) :
    (a+b*z)^2+c*z^4=a^2+2*a*b*z+b^2*z^2+c*z^4 := by ring
theorem spin (u : ℝ) :
    u*(1+u)^2-4*u^2=u*(1-u)^2 := by ring
theorem finiteWindow :
    let F := fun w : ℝ => w^2/4-w^3/6
    F (3/4)-F (1/4)=11/192 := by norm_num
theorem tensor (w u z : ℝ) (h : u=1-w) :
    2*(u*z)^2+w^2*z*(u*z)=u*(1+u^2)*z^2 := by rw [h];ring
theorem massive (w u z m : ℝ) :
    2*(1-4*m)*(z*u-m)^2+w^2*z*(z*u-m)=
    2*(1-4*m)*m^2+(-4*(1-4*m)*u*m-w^2*m)*z+
    (2*(1-4*m)*u^2+w^2*u)*z^2 := by ring
theorem derivative (y d : ℝ) :
    (d*(1-2*y))^2=d^2*(1-4*(y*(1-y))) := by ring
theorem degeneracy (a b d : ℝ) (h : a ≠ 0) (e : b=a) (k : b=a*(1+d^2)) :
    d=0 := by
  have p : a*d^2=0 := by linarith
  have q := (mul_eq_zero.mp p).resolve_left h
  nlinarith
theorem gravRead (a G M : ℝ) :
    11/192*(a*G*M^2/8)= -11/6144*((-4*a)*G*M^2) := by ring
theorem decay (s t : ℝ) :
    (1-t)+(1-s)+(s+t)=2 := by ring
theorem nullCheck (a b v : ℝ) :
    1-a-b+a*b*(1-v)=(1-a)*(1-b)-a*b*v := by ring
theorem odds (a b k : ℝ) (h : k ≠ 0) : a*k*(b/k)=a*b := by field_simp; ring
theorem oddsFix (a k : ℝ) (h : a ≠ 0) (e : a*k=a) : k=1 := by
  apply mul_left_cancel₀ h
  rw [e,mul_one]
theorem axial (T t r : ℝ) :
    T^2+(t^2-r^2)-((T-t)^2-r^2)=2*T*t := by ring
theorem radial (t r : ℝ) : t^2-(t^2-r^2)=r^2 := by ring
theorem angular (t v r s c : ℝ) :
    (v-t)^2-r^2-s^2+2*r*s*c-((v-t)^2-r^2-s^2)=2*r*s*c := by ring
theorem angularUnique (r s x y : ℝ) (h : 0<r) (k : 0<s)
    (a : 2*r*s*x=2*r*s*y) : x=y := by
  have u : 0<2*r*s := by positivity
  exact mul_left_cancel₀ u.ne' a
theorem scaling (r t k : ℝ) (h : k ≠ 0) :
    (r/k^4)*(k*t)^4=r*t^4 := by field_simp; ring
theorem gram (x y z : ℝ) :
    (x-y)^2-(z-y)^2=x^2-z^2-2*y*(x-z) := by ring
theorem twoReadings (e f c : ℝ) (h : e ≠ f)
    (a : (e-f)*c=0) : c=0 := (mul_eq_zero.mp a).resolve_left (sub_ne_zero.mpr h)
theorem thermal (b e p : ℝ) :
    (1+b)*e-b*p=e+b*(e-p) := by ring
theorem weightedVar (a b p : ℝ) :
    p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2=p*(1-p)*(a-b)^2 := by ring
theorem spinZero (x : ℝ) :
    4*x*(1+x)^2-(4*x+(1-x)^2/2)^2= -(1-x)^4/4 := by ring
end L373
#print axioms L373.delta
#print axioms L373.zmax
#print axioms L373.shape
#print axioms L373.strict
#print axioms L373.pole
#print axioms L373.window
#print axioms L373.remove
#print axioms L373.moments
#print axioms L373.contact
#print axioms L373.spin
#print axioms L373.finiteWindow
#print axioms L373.tensor
#print axioms L373.massive
#print axioms L373.derivative
#print axioms L373.degeneracy
#print axioms L373.gravRead
#print axioms L373.decay
#print axioms L373.nullCheck
#print axioms L373.odds
#print axioms L373.oddsFix
#print axioms L373.axial
#print axioms L373.radial
#print axioms L373.angular
#print axioms L373.angularUnique
#print axioms L373.scaling
#print axioms L373.gram
#print axioms L373.twoReadings
#print axioms L373.thermal
#print axioms L373.weightedVar
#print axioms L373.spinZero

namespace L373
theorem boundary (a L c p d : ℝ) (hc : 0<c) (hp : 0<p) :
    c*a*L^2/(48*p)<d ↔ a*L^2<48*p*d/c := by
  rw [div_lt_iff₀ (by positivity : 0<48*p), lt_div_iff₀ hc]
  ring_nf
theorem radius (x y : ℝ) (hx : 0≤x) (hy : 0≤y) :
    x^2<y^2 ↔ x<y := by
  constructor
  · intro h
    by_contra! f
    nlinarith
  · intro h
    nlinarith
theorem cosmic (a : ℝ) : (1-(1-2*a))/2=a := by ring
theorem power (a : ℝ) : 12/5*(1-(1-5*a/12))=a := by ring
theorem orbital (a : ℝ) : -(-4*a)/4=a := by ring
theorem quartic (a g p : ℝ) (hg : 0<g) (hp : 0<p) :
    24*p*(g*a/(24*p))/g=a := by field_simp <;> ring
theorem proper (r p c : ℝ) (hr : 0<r) (hp : 0<p) :
    c*(3/(p*r^4))*(1/r)^2/(48*p)=c/(16*p^2*r^6) := by field_simp <;> ring
theorem forward (r p k : ℝ) (hr : 0<r) (hp : 0<p) :
    (-7*(8*k/r)+8*(8*k/r))*(1/r)^2/(48*p)=k/(6*p*r^3) := by field_simp <;> ring
theorem exchange (a b : ℝ) (h : a-b=b-a) : a=b := by linarith
theorem commonRecoil (x y m : ℝ) (h : x ≠ 0) (k : y ≠ 0) :
    (x/y^2)*(m*y^2/x)=m := by field_simp <;> ring
end L373
#print axioms L373.boundary
#print axioms L373.radius
#print axioms L373.cosmic
#print axioms L373.power
#print axioms L373.orbital
#print axioms L373.quartic
#print axioms L373.proper
#print axioms L373.forward
#print axioms L373.exchange
#print axioms L373.commonRecoil
