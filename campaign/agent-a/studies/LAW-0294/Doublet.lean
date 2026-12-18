import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Doublet

theorem stable (g x y : ℝ) (hg : 0 ≤ g) :
    (1-g)*(x^2+y^2) ≤ x^2+2*g*x*y+y^2 ∧
    x^2+2*g*x*y+y^2 ≤ (1+g)*(x^2+y^2) := by
  constructor <;> nlinarith [mul_nonneg hg (sq_nonneg (x+y)),mul_nonneg hg (sq_nonneg (x-y))]

theorem front (g a : ℝ) (h : ∀ x : ℝ, 2*g*x+(a-1)≤0) : g=0 := by
  by_contra hn
  have e := h ((2-a)/(2*g))
  rw [mul_div_cancel₀ _ (show 2*g≠0 by exact mul_ne_zero (by norm_num) hn)] at e
  linarith

theorem drop (g s m r : ℝ) (hg : 0<g) (hs : 0<s)
    (hr : 0<r) (h : r^2=m^2+g^2*s^2) : m<r := by
  by_contra! hh
  nlinarith [mul_self_le_mul_self hr.le hh, mul_pos (sq_pos_of_pos hg) (sq_pos_of_pos hs)]

theorem bounds (g s m r : ℝ) (hg : 0<g) (hs : 0<s) (hm : 0<m)
    (hr : 0<r) (h : r^2=m^2+g^2*s^2) :
    (1-g)*s<s+m-r ∧ s+m-r<s := by
  have e : r<m+g*s := by
    by_contra! hh
    nlinarith [mul_self_le_mul_self (by positivity : 0≤m+g*s) hh,
      mul_pos hm (mul_pos hg hs)]
  constructor <;> linarith [drop g s m r hg hs hr h]

theorem ratio (g s t m r u : ℝ) (hs : 0<s) (hst : s<t) (hm : 0<m)
    (hr : 0<r) (h : r^2=m^2+g^2*s^2) (j : u^2=m^2+g^2*t^2) :
    s*(m+u)<t*(m+r) := by
  have ht : 0<t := by linarith
  have ht2 : s^2<t^2 := by nlinarith
  have ha : (s*u)^2<(t*r)^2 := by
    rw [mul_pow,mul_pow,j,h]
    nlinarith only [mul_lt_mul_of_pos_left ht2 (sq_pos_of_pos hm)]
  have hb : s*u<t*r := by
    by_contra! hh
    nlinarith [mul_self_le_mul_self (by positivity : 0≤t*r) hh]
  nlinarith

theorem determinant (s M v h d : ℝ) :
   (s*(v^2+h^2))*(M^2+s*(d^2+h^2))-s^2*h^2*(v+d)^2-s*M^2*h^2 =
   s*M^2*v^2+s^2*(v*d-h^2)^2 := by ring

theorem quartic (v a T D k M : ℝ) (h : k*M^2+v*(T-v)=D)
    (ha : a=v) : k*M^2=D-a*(T-a) := by rw [ha]; linarith

theorem noStandardSUSY (p w : ℝ) (hp : 0<p) (h : w^2<p^2)
    (q : 0≤w-p) : False := by nlinarith

theorem loopProjection (p q w z a b f k : ℝ)
    (r : w*p+z*q=1) (e : k=w*(a-f*p)+z*(b-f*q)) :
    k=w*a+z*b-f := by
  linear_combination e - f*r

theorem difference (u a b : ℝ) :
    (u+a)*(u+b)-u^2 = u*(a+b)+a*b := by ring

theorem coeff (u D T dD dT dv : ℝ) :
    (D+u*dD)-(1+u*dv)*(T+u*dT-(1+u*dv)) =
    D-(T-1)+u*(dD-dT+(2-T)*dv)+u^2*dv*(dv-dT) := by ring

theorem commonShift (g f z : ℝ) :
    (f+2*g^2*z)-g^2*z=f+g^2*z := by ring

theorem positivePoly (t : ℝ) (h : 0<t) (ht : t<1/2) :
    0<19*t^8-24*t^4+24*t^2+13 := by
  have h2 : t^2<1 := by nlinarith
  nlinarith [mul_lt_mul_of_pos_left h2 (sq_pos_of_pos h),sq_nonneg (t^4)]

theorem signedPoly (t : ℝ) (h : 0<t) (ht : t<1/2) :
    0<13*t^8-6*t^7+42*t^6+18*t^5-102*t^4+18*t^3+42*t^2-6*t+13 := by
  have h2 : 0<42-102*t^2 := by nlinarith
  have h6 : 0<42-6*t := by linarith
  nlinarith only [ht,mul_pos h2 (sq_pos_of_pos h),mul_pos h6 (pow_pos h 6),
    pow_pos h 5,pow_pos h 3,pow_pos h 8]

theorem obstruction (x den poly t : ℝ) (hd : 0<den) (hp : 0<poly)
    (ht : 0<t) (h : den*x=16*t^2*poly) : 0<x := by
  apply pos_of_mul_pos_right _ hd.le
  rw [h]; positivity

theorem attraction (x : ℝ) (hx : 0<x) : 0<1/(1+x)^3 ∧ 1/(1+x)^3<1 := by
  constructor
  · positivity
  · apply (div_lt_iff₀ (by positivity : 0<(1+x)^3)).mpr
    nlinarith [sq_nonneg x,pow_pos hx 3]

theorem gravity (g k M C U psi phi : ℝ) (a : psi=U)
    (b : 3*(M+C*k)*(phi-psi)=g^2*k*psi) :
    3*(M+C*k)*phi=(3*(M+C*k)+g^2*k)*U := by
  rw [← a]; linarith

theorem rangeLock (g C m : ℝ) (h : 0<C) (hm : 0<m) :
    g^2/(3*C)*(C/m)=g^2/(3*m) := by field_simp; ring

theorem tidal (g l x : ℝ) :
    (g-2*l*x)^2=(g+2*l)^2+(x+1)*(4*l^2*(x-1)-4*g*l) := by ring

theorem phase (n t : ℝ) : 2*n*(t/2)=n*t := by ring
theorem length (q r : ℝ) : (q/2)*(2*r)=q*r := by ring

-- Horner polynomials with a positive leading coefficient, any finite degree.
inductive Leading : (ℝ → ℝ) → Prop
  | base (c : ℝ) (h : 0<c) : Leading (fun _ => c)
  | extend (a : ℝ) (f : ℝ → ℝ) (h : Leading f) : Leading (fun x => a+x*f x)

theorem rising (a : ℝ) (f : ℝ → ℝ) (n c : ℝ) (hc : 0<c) (hn : 0≤n)
    (h : ∀ x y : ℝ, n≤x → x≤y → c≤f x ∧ f x≤f y)
    (x y : ℝ) (hx : n≤x) (hy : x<y) : a+x*f x<a+y*f y := by
  obtain ⟨p,q⟩ := h x y hx hy.le
  have g := mul_lt_mul_of_pos_right hy (lt_of_lt_of_le hc p)
  have b := mul_le_mul_of_nonneg_left q (show 0≤y by linarith)
  linarith

theorem eventual (f : ℝ → ℝ) (h : Leading f) :
    ∃ n c : ℝ, 0<c ∧ 0≤n ∧ ∀ x y : ℝ, n≤x → x≤y → c≤f x ∧ f x≤f y := by
  induction h with
  | base c h => exact ⟨0,c,h,le_rfl,fun x y _ _ => ⟨le_rfl,le_rfl⟩⟩
  | extend a f h ih =>
    obtain ⟨n,c,hc,hn,hf⟩ := ih
    refine ⟨max n ((1-a)/c),1,by norm_num,le_trans hn (le_max_left _ _),?_⟩
    intro x y hx hy
    have nx := le_trans (le_max_left _ _) hx
    have xx := (div_le_iff₀ hc).mp (le_trans (le_max_right _ _) hx)
    obtain ⟨p,q⟩ := hf x y nx hy
    have xp := mul_le_mul_of_nonneg_left p (le_trans hn nx)
    constructor
    · change (1 : ℝ) ≤ a+x*f x; linarith
    · rcases hy.eq_or_lt with eq|lt
      · subst y; exact le_rfl
      · exact (rising a f n c hc hn hf x y nx lt).le

theorem polynomialRatio (a : ℝ) (f : ℝ → ℝ) (h : Leading f) :
    ∃ n : ℝ, ∀ x y : ℝ, n≤x → x<y → a+x*f x<a+y*f y := by
  obtain ⟨n,c,hc,hn,hf⟩ := eventual f h
  exact ⟨n,rising a f n c hc hn hf⟩

theorem copies (d e z p q g : ℝ) :
    2*g^2*(d-(p*q-1)*z/2)+(1-p*q)*(e-g^2*z)=2*g^2*d+(1-p*q)*e := by ring
end Doublet
#print axioms Doublet.stable
#print axioms Doublet.front
#print axioms Doublet.drop
#print axioms Doublet.bounds
#print axioms Doublet.ratio
#print axioms Doublet.determinant
#print axioms Doublet.quartic
#print axioms Doublet.noStandardSUSY
#print axioms Doublet.loopProjection
#print axioms Doublet.difference
#print axioms Doublet.coeff
#print axioms Doublet.commonShift
#print axioms Doublet.positivePoly
#print axioms Doublet.signedPoly
#print axioms Doublet.obstruction
#print axioms Doublet.attraction
#print axioms Doublet.gravity
#print axioms Doublet.rangeLock
#print axioms Doublet.tidal
#print axioms Doublet.phase
#print axioms Doublet.length
#print axioms Doublet.rising
#print axioms Doublet.eventual
#print axioms Doublet.polynomialRatio
#print axioms Doublet.copies
