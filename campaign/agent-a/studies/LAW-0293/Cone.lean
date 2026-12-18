import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Cone

theorem trial (a b t p e : ℝ) :
  a+p^2-e^2+2*b*e+2*t*p=(p+t)^2+(a+b^2-t^2)-(e-b)^2 := by ring

theorem normLower (x y z u v w a b : ℝ) :
  (x*u+y*v+z*w+a*b)^2 ≤ (x^2+y^2+z^2+a^2)*(u^2+v^2+w^2+b^2) := by
  nlinarith only [sq_nonneg (x*v-y*u),sq_nonneg (x*w-z*u),sq_nonneg (x*b-a*u),
    sq_nonneg (y*w-z*v),sq_nonneg (y*b-a*v),sq_nonneg (z*b-a*w)]

theorem combine (p q r dot : ℝ) (hp : 0≤p) (hq : 0≤q)
    (hd : dot^2 ≤ p^2*q^2) (h : r^2=p^2+q^2+2*dot) : r≤p+q := by
  have hh : dot≤p*q := by
    by_contra! h'
    have ha := mul_self_lt_mul_self (mul_nonneg hp hq) h'
    nlinarith
  nlinarith

theorem attain (m n u v p q : ℝ) (hm : 0<m) (hn : 0<n)
    (hp : (m+n)*p=m*u) (hq : (m+n)*q=n*v) (h : u=v) :
    p+q=u := by
  subst v
  apply mul_left_cancel₀ (show m+n≠0 by positivity)
  linarith

-- For ordered trial states with b = b_v-b_u >= 0, t=norm(t_v-t_u).
theorem window (k b t m w : ℝ) (hk : 0<k) (hb : 0≤b) (hw : 0≤w)
    (h : w^2=(k-t)^2+m^2) :
    k ≤ w-b ↔ 2*k*(b+t) ≤ m^2+t^2-b^2 := by
  constructor
  · intro h1
    have h2 := mul_self_le_mul_self (by positivity : 0≤k+b) (show k+b≤w by linarith)
    nlinarith
  · intro h1
    by_contra! h2
    have h3 := mul_self_lt_mul_self hw (show w<k+b by linarith)
    nlinarith

theorem unbounded (d c : ℝ) (hd : 0≤d)
    (h : ∀ k : ℝ, 0<k → 2*k*d≤c) : d=0 := by
  by_contra hn
  have ht : 0<d := lt_of_le_of_ne hd (Ne.symm hn)
  have hc : 0<c := by linarith [h 1 (by norm_num)]
  have hh := h (c/d) (by positivity)
  rw [mul_assoc,div_mul_cancel₀ _ hn] at hh
  linarith

theorem rigid {ι : Type} (b t : ι → ℝ)
    (h : ∀ i j : ι, ∃ c : ℝ, ∀ k : ℝ, 0<k →
      2*k*(|b i-b j|+|t i-t j|)≤c) (i j : ι) :
    b i=b j ∧ t i=t j := by
  obtain ⟨c,hc⟩ := h i j
  have h0 := unbounded _ c (by positivity) hc
  constructor
  · exact sub_eq_zero.mp (abs_eq_zero.mp (by linarith [abs_nonneg (b i-b j),abs_nonneg (t i-t j)]))
  · exact sub_eq_zero.mp (abs_eq_zero.mp (by linarith [abs_nonneg (b i-b j),abs_nonneg (t i-t j)]))

theorem spectator (a b k h : ℝ) (ha : 0<a) (hb : 0<b) (hk : 0≤k) (hh : 0≤h)
    (bound : ∀ t : ℝ, 0<t → 2*k*t*h ≤ a+t^2*b) : (k*h)^2≤a*b := by
  by_cases h0 : k*h=0
  · rw [h0]; nlinarith
  have hp := lt_of_le_of_ne (mul_nonneg hk hh) (Ne.symm h0)
  have g := bound (k*h/b) (by positivity)
  have gg := mul_le_mul_of_nonneg_right g hb.le
  have h1 : 2*k*(k*h/b)*h*b=2*(k*h)^2 := by field_simp; ring
  have h2 : (a+(k*h/b)^2*b)*b=a*b+(k*h)^2 := by field_simp; ring
  rw [h1,h2] at gg
  linarith

theorem bothDirections (k x y c : ℝ)
    (h1 : (k*(x+y))^2≤c) (h2 : (k*(x-y))^2≤c) :
    k^2*(x^2+y^2)≤c := by nlinarith

theorem restSign (m b : ℝ) (hm : 0<m) (h : 0≤ -4*m*b) : b≤0 := by
  by_contra! g
  nlinarith

theorem slope (m b r a : ℝ) (hm : 0<m) (hb : b≤0) (hr : 0≤r)
    (h : a*(m-b)=m*(1-r)) :
    a≤1 ∧ (a=1 ↔ b=0 ∧ r=0) := by
  have h1 : 0<m-b := by linarith
  constructor
  · apply le_of_mul_le_mul_right _ h1
    nlinarith
  · constructor
    · intro ha
      subst a
      constructor <;> nlinarith
    · rintro ⟨rfl,rfl⟩
      nlinarith

theorem positiveKernel (b y : ℝ) (hy : 0≤y)
    (h : ∀ t : ℝ, 0≤2*t*b+t^2*y) : b=0 := by
  have hp : 0<y+1 := by linarith
  have g := h (-b/(y+1))
  have gg := mul_nonneg g (sq_nonneg (y+1))
  have h0 : (2*(-b/(y+1))*b+(-b/(y+1))^2*y)*(y+1)^2 = -b^2*(y+2) := by field_simp; ring
  rw [h0] at gg
  nlinarith [mul_nonneg hy (sq_nonneg b)]

theorem cross (r s c : ℝ) (h : r^2=s^2) (g : c=s-r) :
    c*(s+r)=0 := by rw [g]; nlinarith

theorem energyVertex (k x y p q : ℝ) (h : k=x+y)
    (a : p=x^2+q) : p-(k-x)^2=q+(x-y)*k := by rw [h,a]; ring

theorem aperture (k x y r s c : ℝ) (hk : 0<k) (h : k=x+y) :
    x^2-c+r-(x+(r-s)/(2*k))^2 =
      (y*r+x*s)/k-c-(r-s)^2/(4*k^2) := by
  subst k
  field_simp
  ring

theorem opening (k a d r : ℝ) (ha : 0<a) (hd : 0<d)
    (hr : 0<r) (h : 4*r^2=(d-a)^2+k^2) :
    (a+d)/2<r ↔ 4*a*d<k^2 := by
  constructor <;> intro e <;> by_contra! g <;> nlinarith

theorem overlap (h x y r t : ℝ) (hr : r^2=h^2+x^2) (ht : t^2=h^2+y^2) :
    (r*t+h^2-x*y)*(r*t-h^2+x*y)=h^2*(x+y)^2 := by
  have hm : (r*t)^2=(h^2+x^2)*(h^2+y^2) := by rw [mul_pow,hr,ht]
  nlinarith only [hm]

theorem thresholdPower (u v : ℝ) (h : 0<u) (g : 0<v) :
    0<u*v^3 := by positivity

theorem onShell (x y k r s : ℝ) (hk : 0<k) (hx : 0<x) (hy : 0<y)
    (h : r^2=2*k*x*y*s) : r^2/(2*k*x)+r^2/(2*k*y)=(x+y)*s := by
  rw [h]; field_simp; ring

theorem almostOrthogonal (x err c : ℝ) (hc : 0<c) (h : c*x+err=0) :
    |x|=|err|/c := by
  rw [eq_div_iff hc.ne']
  have g : x*c= -err := by linarith
  rw [← abs_of_pos hc,← abs_mul,g,abs_neg]

theorem reservoir (I z Q w g : ℝ) (hi : 0<I) (h : Q=I*z-g) :
    Q*z-I*z^2/2+w-Q^2/(2*I)=w-g^2/(2*I) := by
  rw [h]; field_simp; ring

theorem wall (w z g : ℝ) : (w-z*g)+z*g+3*z*g-3*z*g=w := by ring
theorem clock (w t : ℝ) : (2*w)*(t/2)=w*t := by ring
theorem ruler (r q : ℝ) : (2*r)*(q/2)=r*q := by ring
end Cone
#print axioms Cone.trial
#print axioms Cone.normLower
#print axioms Cone.combine
#print axioms Cone.attain
#print axioms Cone.window
#print axioms Cone.unbounded
#print axioms Cone.rigid
#print axioms Cone.spectator
#print axioms Cone.bothDirections
#print axioms Cone.restSign
#print axioms Cone.slope
#print axioms Cone.positiveKernel
#print axioms Cone.cross
#print axioms Cone.energyVertex
#print axioms Cone.aperture
#print axioms Cone.opening
#print axioms Cone.overlap
#print axioms Cone.thresholdPower
#print axioms Cone.onShell
#print axioms Cone.almostOrthogonal
#print axioms Cone.reservoir
#print axioms Cone.wall
#print axioms Cone.clock
#print axioms Cone.ruler
