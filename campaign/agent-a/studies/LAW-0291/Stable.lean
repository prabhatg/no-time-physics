import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Stable

-- Free crystal triangle. x=(mass,d(k-q)), y=(0,phase*d(q)).
theorem lattice (a b c dot : ℝ) (ha : 0≤a) (hb : 0≤b)
    (hd : dot^2 ≤ a^2*b^2) (hc : c^2 = a^2+b^2+2*dot) : c-a ≤ b := by
  have h : dot≤a*b := by
    by_contra! e
    nlinarith [mul_nonneg ha hb, mul_pos (sub_pos.mpr e) (show 0<dot+a*b by nlinarith [mul_nonneg ha hb])]
  nlinarith [sq_nonneg (c+a+b)]

theorem latticeStrict (a b c dot : ℝ) (ha : 0<a) (hb : 0<b)
    (hd : dot^2 < a^2*b^2) (hc : c^2 = a^2+b^2+2*dot) : c-a < b := by
  have h : dot<a*b := by
    by_contra! e
    nlinarith [mul_pos ha hb,mul_nonneg (sub_nonneg.mpr e) (show 0≤dot+a*b by nlinarith [mul_pos ha hb])]
  nlinarith [sq_nonneg (c+a+b)]

theorem chargedVertex (a b t : ℝ) (h : a*t=t*b) (hne : a≠b) : t=0 := by
  have z : (a-b)*t=0 := by linarith
  exact (mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr hne)

theorem stressCommutes {R : Type} [Ring R] (Q A T U : R)
    (ha : Q*A=A*Q) (ht : Q*T=T*Q) (hu : Q*U=U*Q) :
    Q*(A*(T+U))=(A*(T+U))*Q := by
  rw [← mul_assoc, ha, mul_assoc, mul_add Q, ht, hu, ← add_mul, mul_assoc]

theorem seagull (a b : ℝ) : 2*a^2 ≤ (a+b)^2+(a-b)^2 := by nlinarith [sq_nonneg b]

theorem chargeOrigin (e f u : ℝ) : (e+u)+(f-u)=e+f := by ring
theorem slopeMismatch (p q : ℝ) (hp : p<1) (hq : q<1) : (p+q)/2<1 := by linarith

theorem sharing (p q x k : ℝ) :
  (p+q)*(p*x^2+q*(k-x)^2) = p*q*k^2+((p+q)*x-q*k)^2 := by ring

theorem harmonicSlope (p q : ℝ) (hp : 0<p) (hq : 0<q) (a : p<1) (b : q<1) :
  2*p*q/(p+q)<1 := by
  apply (div_lt_iff₀ (by linarith : 0<p+q)).mpr
  nlinarith [mul_lt_mul_of_pos_left a hq, mul_lt_mul_of_pos_left b hp]

theorem speed (E var x m : ℝ) (h : var<m)
    (he : x+m ≤ E^2+var) : x<E^2 := by linarith

theorem rootCompare (w u t b j : ℝ) (ht : 0<t) (hj : j<b)
    (h : 0 ≤ 2*t*(j-b)+(w-u)) : u<w := by
  nlinarith [mul_pos ht (sub_pos.mpr hj)]

theorem landau (a b v q : ℝ) (hv : v<1) (hq : 0<q) (h : a-b≤v*q) :
    a<b+q := by nlinarith

theorem pairBound (s e w : ℝ) (hs : s<8) (he : (e-w)^2≤1+s) :
    e<w+3 := by nlinarith

theorem axis (a b t s : ℝ) (ht : 0≤t) (hs : t≤s)
    (hb : 0≤b) (ha : 0<a-b*s) : t/(a-b*t)≤t/(a-b*s) := by
  have hh : 0<a-b*t := by nlinarith
  exact div_le_div_of_nonneg_left ht ha (by nlinarith)

theorem support (u k p r f ep er c d : ℝ) (hu : 0≤u) (hu1 : u≤1) (hf : 0≤f)
    (hk : k≤p+r+f) (hp : u*p+c≤ep) (hr : u*r+d≤er)
    (hc : (1-u)*k<c+d) : k<ep+er+f := by
  nlinarith [mul_le_mul_of_nonneg_left hk hu,mul_le_mul_of_nonneg_right hu1 hf]

theorem triple (u k p r t f e ep er et c d : ℝ) (hu : 0≤u) (hu1 : u≤1)
    (hf : 0≤f) (hk : k≤p+r+t+f) (hp : u*p+c≤ep) (hr : u*r+d≤er)
    (ht : u*t+c≤et) (hc : e<u*k+2*c+d) : e<ep+er+et+f := by
  nlinarith [mul_le_mul_of_nonneg_left hk hu,mul_le_mul_of_nonneg_right hu1 hf]

theorem diameter (p m a b k : ℝ) (hp : p=k+a) (hm : m=k-b) :
    2*k-p-m=b-a := by linarith

theorem ward (e f p q mu a : ℝ) :
    (p^2-(e-mu)^2)-(q^2-(-f-mu)^2)+(p-q)*a =
    (p-q)*(p+q+a)-(e+f)*(e-f-2*mu) := by ring

theorem clock (g p q : ℝ) :
    (1+g*p)-(1+g*q)=g*(p-q) := by ring

theorem strain (g p : ℝ) :
    (1+p)*(1+g*p)=1+(1+g)*p+g*p^2 := by ring

theorem universal (g a b : ℝ) (ha : g*a=1) (hb : g*b=1) : a=b := by
  have hh : g≠0 := by intro e; rw [e,zero_mul] at ha; linarith
  exact mul_left_cancel₀ hh (by linarith)

theorem refresh (x t : ℝ) : (2*x)*(t/2)=x*t := by ring
theorem ruler (x t : ℝ) : (x/2)*(2*t)=x*t := by ring

theorem disconnected (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    (1/a+1/b)^2/(a+b)=1/(a*a*b)+1/(b*b*a) := by
  field_simp
  ring

-- If the upper endpoint were below the next first zero, this test would be PSD.
theorem rayLandau (e E q b j m v : ℝ)
    (hq : 0<q) (hb : 0<b) (h : j^2+m≤b^2+v) (hg : v<m)
    (test : e+q≤E → 0 ≤ 2*q*j+q^2-(2*q*b+q^2)) :
    E-e<q := by
  by_contra! h0
  have hj : j<b := by
    by_contra! hh
    nlinarith [mul_nonneg (sub_nonneg.mpr hh) (show 0≤j+b by linarith)]
  have ht := test (by linarith)
  nlinarith [mul_pos hq (sub_pos.mpr hj)]

theorem invariantStress {R : Type} [Ring R] (Q f t u : R) (a : ℕ)
    (hf : Q*f=f*Q) (ht : Q*t=t*Q) (hu : Q*u=u*Q) :
    Q*((f*(t+u))^a)=((f*(t+u))^a)*Q := by
  induction a with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ← mul_assoc, ih, mul_assoc, stressCommutes Q f t u hf ht hu]
    simp only [mul_assoc]

theorem pairedVertex (f a b : ℝ) :
    ((f*(a+b))^2+(f*(a-b))^2)/2=(f*a)^2+(f*b)^2 := by ring

theorem distinguish (p m g : ℝ) (h : 0<m) (hx : p≠0)
    (hg : g^2=p^2+m^2) : m < |g| := by
  nlinarith [sq_abs g,abs_nonneg g,sq_pos_of_ne_zero hx]

theorem benchmark :
    (2*(3/4 : ℝ)*(9/10))/(3/4+9/10)=9/11 ∧
    (10/9 : ℝ)*(3/4)=5/6 ∧ (10/9 : ℝ)*(9/10)=1 := by
  exact ⟨by ring,by ring,by ring⟩


-- Inverse kinetic slopes l,r. The redshift has no free detector offset here.
theorem minimax (l r A B R e : ℝ) (hl : 0<l) (hr : 0<r)
    (ha : 1-e≤A) (hb : 1-e≤B) (hc : R≤1+e) (h : 2*R=l*A+r*B) :
    (l+r-2)/(l+r+2) ≤ e := by
  apply (div_le_iff₀ (by linarith : 0<l+r+2)).mpr
  nlinarith [mul_le_mul_of_nonneg_left ha hl.le,mul_le_mul_of_nonneg_left hb hr.le]

theorem optimal (l r : ℝ) (hl : 0<l) (hr : 0<r) :
    let e := (l+r-2)/(l+r+2)
    2*(1+e)=l*(1-e)+r*(1-e) := by
  dsimp
  have hh : 0<l+r+2 := by linarith
  field_simp
  ring

theorem pairLimit (e a b : ℝ)
    (ha : 1-e≤3/4*a) (hb : 1-e≤9/10*b) (hc : (a+b)/2≤1+e) : 1/10≤e := by
  linarith

theorem commonLimit (e a : ℝ) (ha : 1-e≤3/4*a) (hc : a≤1+e) :
    1/7≤e := by linarith

theorem sensorCost (e a b d : ℝ) (ha : 1-e≤3/4*a) (hb : 1-e≤9/10*b)
    (hc : (a+b)/2+d≤1+e) : d≤(20*e-2)/9 := by linarith

theorem sharingGrid (n j : ℝ) :
    (3/4)*j^2+(9/10)*(n-j)^2 =
    9/22*n^2+33/20*(j-6/11*n)^2 := by ring

theorem endpointGain (x y z w a b c d : ℝ) :
    (a*c*x)*(b*d*y)*(z*w) = (a*d*z)*(b*c*w)*(x*y) := by ring

end Stable
#print axioms Stable.lattice
#print axioms Stable.latticeStrict
#print axioms Stable.chargedVertex
#print axioms Stable.stressCommutes
#print axioms Stable.seagull
#print axioms Stable.chargeOrigin
#print axioms Stable.slopeMismatch
#print axioms Stable.sharing
#print axioms Stable.harmonicSlope
#print axioms Stable.speed
#print axioms Stable.rootCompare
#print axioms Stable.landau
#print axioms Stable.pairBound
#print axioms Stable.axis
#print axioms Stable.support
#print axioms Stable.triple
#print axioms Stable.diameter
#print axioms Stable.ward
#print axioms Stable.clock
#print axioms Stable.strain
#print axioms Stable.universal
#print axioms Stable.refresh
#print axioms Stable.ruler
#print axioms Stable.disconnected
#print axioms Stable.rayLandau
#print axioms Stable.invariantStress
#print axioms Stable.pairedVertex
#print axioms Stable.distinguish
#print axioms Stable.benchmark
#print axioms Stable.minimax
#print axioms Stable.optimal
#print axioms Stable.pairLimit
#print axioms Stable.commonLimit
#print axioms Stable.sensorCost
#print axioms Stable.sharingGrid
#print axioms Stable.endpointGain
