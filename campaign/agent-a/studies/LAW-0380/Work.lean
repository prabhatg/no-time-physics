import Mathlib
noncomputable section
namespace L380
open Finset

def test (x y z : ℝ) := 8*x-9*y+z
def obs (a b t : ℝ) := a+b*t^3
def newton (k g t r : ℝ) := k*g*t^2/r^2
theorem scale (k g t r s : ℝ) (hs : s≠0) :
    newton k g (s*t) (s*r)=newton k g t r := by
  unfold newton
  rw [mul_pow, mul_pow, ← mul_div_mul_left (k*g*t^2) (r^2) (pow_ne_zero 2 hs)]
  ring
theorem action (T a b s : ℝ) (hs : s ≠ 0) :
    (s*T)*(1/(s*a)-1/(s*b))=T*(1/a-1/b) := by
  simp only [one_div,mul_inv]
  rw [← mul_sub]
  calc
    _ = (s*s⁻¹)*(T*(a⁻¹-b⁻¹)) := by ring
    _ = _ := by rw [mul_inv_cancel₀ hs,one_mul]
theorem tidal (r t s : ℝ) : s*r*(s*t)^2 = s^3*(r*t^2) := by ring
theorem quadrupole (r t s : ℝ) : (s*r)^2*(s*t)^2 = s^4*(r^2*t^2) := by ring
theorem null (a b : ℝ) : test (obs a b 1) (obs a b 2) (obs a b 4)=0 := by
  unfold test obs
  ring
theorem predict (x y z : ℝ) : test x y z=0 ↔ z=9*y-8*x := by
  unfold test
  constructor <;> intro h <;> linarith
theorem fits (x y : ℝ) : obs ((8*x-y)/7) ((y-x)/7) 1=x ∧
    obs ((8*x-y)/7) ((y-x)/7) 2=y := by
  unfold obs
  constructor <;> ring
theorem unique (a b c : ℝ) (h : a+b+c=0) (j : a+8*b+64*c=0) :
    a=8*c ∧ b= -9*c := by constructor <;> linarith
theorem superpose (a b x y z : ℝ) :
    test (obs a b 1+x) (obs a b 2+y) (obs a b 4+z)=test x y z := by
  unfold test obs
  ring
theorem excess (d : ℝ) : test d (16*d) (256*d)=120*d := by unfold test; ring
theorem constantSignal (d : ℝ) : test d d d=0 := by unfold test; ring
theorem mimic (x y z u v w : ℝ) :
    test (x+(u-x)) (y+(v-y)) (z+(w-z))=test u v w := by simp
theorem pole (x y z : ℝ) (h : 0 < x-y) (k : y-z ≤ 4*(x-y)) :
    4*(x-y) ≤ test x y z ∧ 0 < test x y z := by
  unfold test
  constructor <;> linarith
theorem kernel (t : ℝ) (p : 0<t) (q : t≤1) :
    0 < 8*t-4*t^2 ∧ 4*t ≤ 8*t-4*t^2 := by
  constructor <;> nlinarith
theorem decreasing (a b : ℝ) (hb : b≤1) (h : a<b) :
    8*a-4*a^2 < 8*b-4*b^2 := by nlinarith
theorem arc (x y a b : ℝ) (hx : 0<x) (hy : y ≤ 4*x)
    (p : 3/4*x ≤ a) (q : b ≤ 4/3*y) : b < 8*a := by linarith
theorem mix {ι : Type} (s : Finset ι) (w x y z : ι → ℝ)
    (p : ∀ i ∈ s, 0 ≤ w i)
    (q : ∀ i ∈ s, 0 ≤ test (x i) (y i) (z i)) :
    0 ≤ test (∑ i ∈ s, w i*x i) (∑ i ∈ s, w i*y i) (∑ i ∈ s, w i*z i) := by
  unfold test
  rw [mul_sum,mul_sum,← sum_sub_distrib,← sum_add_distrib]
  apply sum_nonneg
  intro i hi
  have h := mul_nonneg (p i hi) (q i hi)
  unfold test at h
  linarith
theorem weight {ι : Type} (s : Finset ι) (w f : ι → ℝ) (lo : ℝ)
    (p : ∀ i ∈ s, 0 ≤ w i) (q : ∀ i ∈ s, lo ≤ f i)
    (n : ∑ i ∈ s, w i=1) : lo ≤ ∑ i ∈ s, w i*f i := by
  have h := sum_le_sum (s:=s) (fun i hi => mul_le_mul_of_nonneg_left (q i hi) (p i hi))
  rw [← sum_mul,n,one_mul] at h
  exact h
theorem recoil (m h k : ℝ) (hm : m ≠ 0) (hh : h ≠ 0) :
    m/h*(h*k/m)=k := by field_simp; ring
theorem arm (r d : ℝ) (l : r-d ≠ 0) (u : r+d ≠ 0) :
    1/(r-d)-1/(r+d)=2*d/((r-d)*(r+d)) := by field_simp; ring
theorem even (r v : ℝ) : (r+v)^2+(r-v)^2=2*(r^2+v^2) := by ring
theorem momentum (p q k : ℝ) : (p+k)+(q-k)=p+q := by ring
theorem energy (p q k : ℝ) : (p+k)^2+(q-k)^2-(p^2+q^2)=2*k*(p-q+k) := by ring
theorem packet (x d : ℝ) : x-2*(x+d)+(x+2*d)=0 := by ring
theorem env (p q d : ℝ) : (p+d)+(q-d)=p+q := by ring
theorem fringe (a b : ℝ) : (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring
theorem quench (a b : ℝ) : a^2+b^2-2*a*b=(a-b)^2 := by ring
theorem four (x y z : ℝ) (h : x + y = z) :
    (x+y)^2-z^2=0 := by rw [h,sub_self]
theorem cutoff (p q d : ℝ) (h : p-q≤d) (j : q-p≤d) : |p-q|≤d := by
  rw [abs_le]
  constructor <;> linarith
theorem bias (p q a b : ℝ) :
    (p*a+(1-p)*b)-(q*a+(1-q)*b)=(p-q)*(a-b) := by ring
theorem visibility (a b p : ℝ) :
    (p*a+(1-p)*b)^2+(p*b-(1-p)*a)^2=(p^2+(1-p)^2)*(a^2+b^2) := by ring
theorem precision (a b c d : ℝ) (h : |a|≤d) (j : |b|≤d) (k : |c|≤d) :
    |test a b c|≤18*d := by
  unfold test
  simp only [abs_le] at *
  constructor <;> linarith
theorem overlap (t r s : ℝ) : (s*t-s*r/2)^2=s^2*(t-r/2)^2 := by ring
theorem clock (t v : ℝ) (ht : 0≤t) (hv : 0≤v) (h : t^2=v^2) : t=v := by nlinarith
theorem gap (t x y : ℝ) (a : x≤2*t) (b : y≤2*t)
    (h : (t-x/2)^2=(t-y/2)^2) : x=y := by nlinarith
theorem ratio (d a b : ℝ) (hd : d≠0) : (d*a)/(d*b)=a/b := by
  simp [mul_div_mul_left _ _ hd]
theorem conformal (r v s : ℝ) (h : s≠0) : r/s^2*(s^2*v)=r*v := by field_simp; ring
theorem separate (x y : ℝ) (h : x+y=0) : x= -y := by linarith
theorem signSym (k x y : ℝ) : (k*x-k*y)^2=k^2*(x-y)^2 := by ring
theorem invisible (x b d : ℝ) : (x+d)+(b-d)=x+b := by ring
theorem support (x y z : ℝ) : test x y z=7*((x-y)+(x-2*y+z)/7) := by
  unfold test
  ring
-- All completions are conditional on one fixed order and stated laws.
def Selected {P X : Type} (f : P → X) : Prop := ∀ a b, f a=f b
def Ident {P X Y : Type} (law : P → Y) (f : P → X) : Prop :=
  ∀ a b, law a = law b → f a=f b
theorem selects {P X : Type} [Nonempty P] (f : P → X) :
    Selected f ↔ ∃ v, ∀ a, f a=v := by
  constructor
  · intro h
    obtain ⟨a⟩ := ‹Nonempty P›
    exact ⟨f a, fun b => h b a⟩
  · rintro ⟨v,h⟩ a b
    rw [h a,h b]
theorem onlyOrder {P X : Type} (f : P → X) :
    Selected f ↔ Ident (fun _ : P => ()) f :=
  ⟨fun h a b _ => h a b, fun h a b => h a b rfl⟩
theorem impliesIdent {P X Y : Type} {f : P → X} (l : P → Y) (h : Selected f) :
    Ident l f := fun a b _ => h a b

def mark (x : ℕ) : ℝ := (x:ℝ)/(1+x)
theorem markKnown : Ident mark (fun x => x) := by
  intro x y e
  unfold mark at e
  have h := (div_eq_div_iff (by positivity : (1:ℝ)+x≠0) (by positivity : (1:ℝ)+y≠0)).mp e
  have j : (x:ℝ) = y := by nlinarith
  exact_mod_cast j
theorem markFree : ¬ Selected (fun x : ℕ => x) := by
  intro h
  have e : (0:ℕ)=1 := h 0 1
  omega

inductive Lever where
  | frame | dispersion | density | slope | drive | contact | census | offset
  deriving DecidableEq

def toggle (i : Lever) (x : Lever → ℝ) (a : ℝ) : Lever → ℝ :=
  fun j => if j=i then a else x j
theorem other (i j : Lever) (x : Lever → ℝ) (a : ℝ) (h : j ≠ i) :
    toggle i x a j=x j := by simp [toggle,h]
theorem freeLever (i : Lever) : ¬Selected (fun x : Lever → ℝ => x i) := by
  intro h
  have e := h (toggle i (fun _ => 0) 1) (fun _ => 0)
  norm_num [toggle] at e
theorem law371 : ¬Selected (fun x : Lever → ℝ => x .frame) := freeLever .frame
theorem law372 : ¬Selected (fun x : Lever → ℝ => x .dispersion) := freeLever .dispersion
theorem law373 : ¬Selected (fun x : Lever → ℝ => x .density) := freeLever .density
theorem law374 : ¬Selected (fun x : Lever → ℝ => x .slope) := freeLever .slope
theorem law375 : ¬Selected (fun x : Lever → ℝ => x .drive) := freeLever .drive
theorem law376 : ¬Selected (fun x : Lever → ℝ => x .contact) := freeLever .contact
theorem law377 : ¬Selected (fun x : Lever → ℝ => x .census) := freeLever .census
theorem law378 : ¬Selected (fun x : Lever → ℝ => x .offset) := freeLever .offset

def localTerm (v m g l f x : ℝ) := v + m*x^2 + g*f^2 + l*x^4
theorem vacuum (v m g l : ℝ) : localTerm v m g l 0 0=v := by simp [localTerm]
theorem shiftMatter (v m g l f x u w : ℝ) :
    localTerm v m (g+u) (l+w) f x - localTerm v m g l f x = u*f^2+w*x^4 := by
  unfold localTerm
  ring
theorem constFree (v m g l f x u : ℝ) :
    localTerm (v+u) m g l f x - localTerm v m g l f x = u := by
  unfold localTerm
  ring
theorem scalarProbe (v m g l : ℝ) : localTerm v m g l 0 1 - v - m=l := by
  unfold localTerm
  ring
theorem gaugeProbe (v m g l : ℝ) : localTerm v m g l 1 0 - v=g := by
  unfold localTerm
  ring
def matter (g l : ℝ) := (g,l)
theorem gaugeOpen : ¬Selected (fun p : ℝ × ℝ => 1+p.1^2) := by
  intro h
  have e := h (0,0) (1,0)
  norm_num at e
theorem quarticOpen : ¬Selected (fun p : ℝ × ℝ => p.2^2) := by
  intro h
  have e := h (0,0) (0,1)
  norm_num at e
theorem extensivity (e d k : ℝ) (hd : d≠0) (hk : k≠0) :
    (k*e)/(k*d) = e/d := by field_simp; ring
theorem subdivide (e d : ℝ) (h : d>0) (k : e≠d) :
    (e+1)/(d+1) ≠ e/d := by
  intro eq
  have v := (div_eq_div_iff (by positivity : d+1≠0) (by positivity : d≠0)).mp eq
  apply k
  nlinarith
theorem chain (a b c d : ℝ) (hb : b ≠ 0) (hc : c ≠ 0) :
    (a/b)*(b/c)*(c/d)=a/d := by
  by_cases hd : d=0
  · simp [hd]
  · field_simp
theorem shiftPivot (x y z : ℝ) : (x-y)+(y-z)=x-z := by ring
theorem mirror (k t r h m n : ℝ) (hm : m≠0) (hn : n≠0) (hr : r=m/n) :
    h*k^2*t/(2*m)=(h*k/n)*k*t/(2*r) := by
  rw [hr]
  field_simp
  <;> ring_nf <;> simp
-- Exploratory single trace extension. Indices multiplied by ten.
def I1 (q u d l e : ℝ) := q+8*u+2*d+3*l+6*e
def I3 (q u d : ℝ) := 10*q+5*u+5*d
theorem anomalySum (q u d l e : ℝ) :
    I3 q u d-I1 q u d l e =
    -(2*q-u-d)+8*(q-2*u+d)+9*(q-l)-6*(q-2*u+d-l+e) := by
  unfold I1 I3
  ring
theorem commonTrace (q u d l e : ℝ)
    (a : 2*q-u-d=0) (b : q-2*u+d=0) (c : q-l=0) (f : q-2*u+d-l+e=0) :
    q=u ∧ u=d ∧ d=l ∧ l=e := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith
theorem positiveHiggs (q u d l e h : ℝ)
    (a : 2*q-u-d=0) (b : q-2*u+d=0) (c : q-l=0) (f : q-2*u+d-l+e=0)
    (p : 0≤h) : I3 q u d ≤ I1 q u d l e+3*h := by
  have he := anomalySum q u d l e
  linarith
theorem defectBound (a b c d r : ℝ) (p : |a|≤r) (q : |b|≤r) (s : |c|≤r) (t : |d|≤r) :
    abs (-a+8*b+9*c-6*d) ≤ 24*r := by
  simp only [abs_le] at *
  constructor <;> linarith
theorem missing (i j k d : ℝ) (p : i≤j) (h : k=i+d) : k-j≤d := by linarith
end L380
#print axioms L380.scale
#print axioms L380.action
#print axioms L380.tidal
#print axioms L380.quadrupole
#print axioms L380.null
#print axioms L380.predict
#print axioms L380.fits
#print axioms L380.unique
#print axioms L380.superpose
#print axioms L380.excess
#print axioms L380.constantSignal
#print axioms L380.mimic
#print axioms L380.pole
#print axioms L380.kernel
#print axioms L380.decreasing
#print axioms L380.arc
#print axioms L380.mix
#print axioms L380.weight
#print axioms L380.recoil
#print axioms L380.arm
#print axioms L380.even
#print axioms L380.momentum
#print axioms L380.energy
#print axioms L380.packet
#print axioms L380.env
#print axioms L380.fringe
#print axioms L380.quench
#print axioms L380.four
#print axioms L380.cutoff
#print axioms L380.bias
#print axioms L380.visibility
#print axioms L380.precision
#print axioms L380.overlap
#print axioms L380.clock
#print axioms L380.gap
#print axioms L380.ratio
#print axioms L380.conformal
#print axioms L380.separate
#print axioms L380.signSym
#print axioms L380.invisible
#print axioms L380.support
#print axioms L380.selects
#print axioms L380.onlyOrder
#print axioms L380.impliesIdent
#print axioms L380.markKnown
#print axioms L380.markFree
#print axioms L380.other
#print axioms L380.freeLever
#print axioms L380.law371
#print axioms L380.law372
#print axioms L380.law373
#print axioms L380.law374
#print axioms L380.law375
#print axioms L380.law376
#print axioms L380.law377
#print axioms L380.law378
#print axioms L380.vacuum
#print axioms L380.shiftMatter
#print axioms L380.constFree
#print axioms L380.scalarProbe
#print axioms L380.gaugeProbe
#print axioms L380.gaugeOpen
#print axioms L380.quarticOpen
#print axioms L380.extensivity
#print axioms L380.subdivide
#print axioms L380.chain
#print axioms L380.shiftPivot
#print axioms L380.mirror
#print axioms L380.anomalySum
#print axioms L380.commonTrace
#print axioms L380.positiveHiggs
#print axioms L380.defectBound
#print axioms L380.missing
