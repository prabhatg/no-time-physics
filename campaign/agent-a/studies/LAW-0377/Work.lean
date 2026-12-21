import Mathlib
noncomputable section
namespace L377
open Finset

def A (p q : ℝ) := q-p
def B (p q r : ℝ) := (p-4*q+3*r)/4
theorem shell (p q r c : ℝ) (h : q=c*p) (k : 3*r= (4*c^2-1)*p) :
    B p q r=c*A p q := by
  unfold A B
  rw [k,h]
  ring
theorem nullA (x : ℝ) : A x x=0 := sub_self _
theorem nullB (x : ℝ) : B x x x=0 := by unfold B; ring
theorem localCancellation (a b c d w x y z : ℝ) :
    (w+a+c)-(x+a+d)-(y+b+c)+(z+b+d)=w-x-y+z := by ring
theorem contrast (p q r s u v : ℝ) :
    A (B (p*s) (q*s) (r*s)) (B (p*u) (q*u) (r*u)) +v =
      B p q r*A s u+v := by unfold A B; ring
theorem reciprocal (t : ℝ) (h : t≠0) :
    t*(t+t⁻¹)-t^2=1 := by field_simp; ring
theorem shellRecurrence (t c w : ℝ) (ht : t≠0) (hc : t+t⁻¹=2*c) :
    w*t=2*(w*c)-w/t := by
  rw [show 2*(w*c)=w*(2*c) by ring,←hc]
  field_simp
  ring

-- Weighted variance identity, used with c = cosh u and c = exp(-u).
theorem variance (s : Finset ℕ) (w c : ℕ → ℝ) (m : ℝ) :
    (∑ i ∈ s, w i*(c i-m)^2) =
    (∑ i ∈ s, w i*(c i)^2)-2*m*(∑ i ∈ s, w i*c i)+m^2*(∑ i ∈ s, w i) := by
  rw [mul_sum,mul_sum,←sum_sub_distrib,←sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem gram (s : Finset ℕ) (w c : ℕ → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (x y z : ℝ) (hx : ∑ i ∈ s, w i=x) (hy : ∑ i ∈ s, w i*c i=y)
    (hz : ∑ i ∈ s, w i*(c i)^2=z) (p : 0<x) :
    y^2 ≤ x*z := by
  have a : 0 ≤ ∑ i ∈ s, w i*(c i-y/x)^2 :=
    sum_nonneg (fun i hi => mul_nonneg (hw i hi) (sq_nonneg _))
  rw [variance,hx,hy,hz] at a
  field_simp at a
  have b := (le_div_iff₀ (show 0 < x*x^2 by positivity)).mp a
  by_contra! bad
  nlinarith only [b,mul_pos (sq_pos_of_pos p) (sub_pos.mpr bad)]
theorem equality (s : Finset ℕ) (w c : ℕ → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (h : (∑ i ∈ s, w i*(c i)^2)-2*(∑ i ∈ s, w i*c i)+(∑ i ∈ s, w i)=0)
    (j : ℕ) (hj : j ∈ s) (hp : 0<w j) : c j=1 := by
  have a := variance s w c 1
  have b : (∑ i ∈ s, w i*(c i-1)^2)=0 := by rw [a]; simpa using h
  have d := (sum_eq_zero_iff_of_nonneg (fun i hi =>
    mul_nonneg (hw i hi) (sq_nonneg (c i-1)))).mp b j hj
  have e := (mul_eq_zero.mp d).resolve_left hp.ne'
  nlinarith
theorem pairGap (w v x y : ℝ) :
    (w+v)*(w*x^2+v*y^2)-(w*x+v*y)^2=w*v*(x-y)^2 := by ring
theorem distanceGap (w v x y : ℝ) (hx : x≠0) (hy : y≠0) :
    (w*x+v*y)*(w/x+v/y)-(w+v)^2=w*v*(x-y)^2/(x*y) := by field_simp; ring
theorem reciprocalVariance (s : Finset ℕ) (w t : ℕ → ℝ) (p : ℝ)
    (ht : ∀ i ∈ s, 0<t i) :
    (∑ i ∈ s, w i/t i*(t i-p)^2)=
      (∑ i ∈ s,w i*t i)-2*p*(∑ i ∈ s,w i)+p^2*(∑ i ∈ s,w i/t i) := by
  rw [mul_sum,mul_sum,←sum_sub_distrib,←sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  have := ht i hi
  field_simp
  ring
theorem displaced (s : Finset ℕ) (w t : ℕ → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ht : ∀ i ∈ s, 0<t i)
    (x y f : ℝ) (hx : ∑ i ∈ s,w i=x) (hf : ∑ i ∈ s,w i*t i=f)
    (hr : ∑ i ∈ s,w i/t i=2*y-f) (p : 0<f) :
    x^2 ≤ f*(2*y-f) := by
  have a : 0 ≤ ∑ i ∈ s, w i/t i*(t i-f/x)^2 :=
    sum_nonneg (fun i hi => mul_nonneg (div_nonneg (hw i hi) (ht i hi).le) (sq_nonneg _))
  have h : 0<x := by
    rw [←hx]
    have ex : ∃ i ∈ s, 0<w i := by
      by_contra! h
      have z : (∑ i ∈ s,w i*t i) ≤ 0 :=
        sum_nonpos (fun i hi => mul_nonpos_of_nonpos_of_nonneg (h i hi) (ht i hi).le)
      linarith
    exact sum_pos' hw ex
  rw [reciprocalVariance s w t _ ht,hx,hf,hr] at a
  field_simp at a
  apply le_of_not_gt
  intro b
  have a := (le_div_iff₀ (sq_pos_of_pos h)).mp a
  nlinarith only [a,mul_pos p (sub_pos.mpr b)]
theorem lowerBranch (x y f : ℝ) (h : x^2 ≤ f*(2*y-f)) :
    y - Real.sqrt (y^2-x^2) ≤ f := by
  have a : (y-f)^2 ≤ y^2-x^2 := by nlinarith
  have b := Real.sqrt_le_sqrt a
  rw [Real.sqrt_sq_eq_abs] at b
  linarith [le_abs_self (y-f)]
theorem forceOnly (t c a b : ℝ) (ht : t≠0) (hc : 2*c=t+t⁻¹) :
    (a+2*b)*t^2+(a-2*b)/t^2+2*a-
    4*c*((a+b)*t+(a-b)/t)+4*c^2*a=0 := by
  have e : c=(t+t⁻¹)/2 := by linarith
  rw [e]
  field_simp
  ring
theorem forceReading (a u r : ℝ) : a*(1+r*u)-a=r*(a*u) := by ring
theorem oddLoads (a b d x y : ℝ) :
    (a+x)*(b+y)+a*b-(a+x)*b-a*(b+y)+d=x*y+d := by ring
theorem shellWork (a b d : ℝ) : ((a+d)-(b+d))=a-b := by ring
theorem switch (p q r s : ℝ) :
    (p-q)-(r-s)=(p-r)-(q-s) := by ring
theorem optical (k f r : ℝ) (hk : k≠0) :
    (k*f)*(r/k)=f*r := by field_simp; ring
theorem width (p q x y : ℝ) : ((p+x)-(p-x))-((q+y)-(q-y))=2*(x-y) := by ring
theorem oscillator (k m x : ℝ) :
    (m*x)^2*k=m^2*(k*x^2) := by ring
theorem aperture (p a x : ℝ) : (p+a)*(x-a)-p*x=a*(x-p-a) := by ring
theorem nuisance (a b c d : ℝ) :
    a*(c+d)-c*(a+b)=a*d-b*c := by ring
theorem stored (x y a : ℝ) : (x-a)+(y+a)=x+y := by ring
theorem projected (p q x y : ℝ) :
    (p*x+q*y)^2+(p*y-q*x)^2=(p^2+q^2)*(x^2+y^2) := by ring
theorem limitMix (x y a b : ℝ) (ha : 0≤a) (hb : 0≤b)
    (hx : 0≤x) (hy : 0≤y) : 0≤a*x+b*y :=
  add_nonneg (mul_nonneg ha hx) (mul_nonneg hb hy)

-- Weinberg assumptions enter through conservation and the leading soft Ward identity.
theorem exchange (g h p q : ℝ) (cons : p+q=0) (ward : g*p+h*q=0) (hp : p≠0) :
    g=h := by
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (g-h)*p=0 by
    linear_combination ward - h*cons)).resolve_right hp
theorem connected {I : Type} (E : I → I → Prop) (g : I → ℝ)
    (edge : ∀ i j, E i j → ∃ p q : ℝ, p+q=0 ∧ g i*p+g j*q=0 ∧ p≠0)
    (i j : I) (path : Relation.ReflTransGen E i j) : g i=g j := by
  induction path with
  | refl => rfl
  | tail _ h ih =>
    obtain ⟨p,q,a,b,c⟩ := edge _ _ h
    exact ih.trans (exchange _ _ p q a b c)
theorem freeStrength (g p q : ℝ) (h : p+q=0) : g*p+g*q=0 := by
  rw [←mul_add,h,mul_zero]
theorem composite (g a b bind : ℝ) :
    g*a+g*b-g*bind=g*(a+b-bind) := by ring
theorem clock (g a b : ℝ) (h : a≠b) : (g*a-g*b)/(a-b)=g := by
  rw [←mul_sub,mul_div_cancel_right₀ _ (sub_ne_zero.mpr h)]
theorem supported (k a b x : ℝ) : k*(a+x)+k*(b-x)=k*(a+b) := by ring

def census (ns nw nv ξ : ℝ) := ns*(1-6*ξ)+nw-4*nv
theorem quarks : (3:ℕ)*(2*3+3+3)=36 := by decide
theorem species (n ξ : ℝ) :
    census 4 (36+9+n) (8+3+1) ξ=1+n-24*ξ := by unfold census; ring
theorem minimal : census 4 45 12 0=1 ∧ census 4 48 12 0=4 := by norm_num [census]
theorem conformal : census 4 45 12 (1/6)= -3 ∧ census 4 48 12 (1/6)=0 := by norm_num [census]
theorem ghost (v q : ℝ) :
    v*(4-6)-2*q*v=v*(-2-2*q) := by ring
theorem vectorModes (v : ℝ) : 4*v-2*v=2*v := by ring
theorem modifiedGauge (q : ℝ) : 48+12*(-2-2*q)=24*(1-q) := by ring
theorem countFreedom (n x g : ℝ) : (n+x)*g-n*g=x*g := by ring
theorem spacing (g ℓ c π : ℝ) (hp : π≠0)
    (h : 12*π*ℓ^2=g*c) : ℓ^2=g*c/(12*π) := by
  apply (eq_div_iff (by positivity : (12:ℝ)*π≠0)).mpr
  linarith
theorem cross (g l c p σ α : ℝ) (hg : g≠0)
    (h : 12*p*l^2=g*c) (k : α*l^2=8*p*g*σ) : α*c=96*p^2*σ := by
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show (α*c-96*p^2*σ)*g=0 by
    linear_combination 12*p*k - α*h)).resolve_right hg
theorem density (l p g c : ℝ) (h : 12*p*l^2=g*c) :
    l^4*144*p^2=g^2*c^2 := by
  calc
    _ = (12*p*l^2)^2 := by ring
    _ = _ := by rw [h]; ring
theorem noSign (p g c l : ℝ) (hp : 0<p) (hg : 0<g) (hc : c≤0)
    (hl : 0<l) : 12*p*l^2≠g*c := by
  exact ne_of_gt (lt_of_le_of_lt (mul_nonpos_of_nonneg_of_nonpos hg.le hc) (by positivity))
theorem amplitudeFloor (p c α : ℝ) (hp : 3<p) (hc : 0<c) (hb : c≤4)
    (h : α*c=96*p^2) : 216<α := by
  have k : 0 < 96*p^2 := by positivity
  have r : 0<α := pos_of_mul_pos_left (by linarith : 0<α*c) hc.le
  nlinarith [mul_le_mul_of_nonneg_left hb r.le]
theorem scaleFreedom (p c σ α t : ℝ) (h : α*c=96*p^2*σ) :
    α*(t*c)=96*p^2*(t*σ) := by linear_combination t*h
theorem units (a v h : ℝ) (hv : v ≠ 0) (hh : h ≠ 0) :
    (a/(3*h^2*v))*(3*h^2*v)=a := by field_simp
theorem markVariance (n σ l : ℝ) : (n*σ^2)*l^4=n*l^4*σ^2 := by ring
theorem thermalCount (ns nw nv : ℝ) :
    ns+2*nw+2*nv-census ns nw nv 0 = nw+6*nv := by unfold census; ring

-- Phase cost for count parameter, conditional on a quantum rotation and a common variance.
theorem wrappedFloor (n c r : ℝ) (hn : 0≤n)
    (robertson : c^2 ≤ 4*n*(1-c^2)) (wrapped : 1-c^2≤r) :
    1 ≤ (4*n+1)*r := by
  nlinarith [mul_le_mul_of_nonneg_left wrapped hn]
theorem markFloor (n c r a : ℝ) (hn : 0≤n)
    (robertson : c^2 ≤ 4*n*(1-c^2)) (wrapped : 1-c^2≤r)
    (mark : a^2=n*r) : n≤(4*n+1)*a^2 := by
  rw [mark]
  nlinarith only [mul_le_mul_of_nonneg_left (wrappedFloor n c r hn robertson wrapped) hn]
theorem graphCount (m : ℤ) : 2*m-((m+2)-1)=m-1 := by ring
theorem rankOne (a b c d : ℝ) : (a*c)*(b*d)-(a*d)*(b*c)=0 := by ring
theorem orderTag (q u v x : ℝ) : 2*u*(q^2*v)-(q*x)^2=q^2*(2*u*v-x^2) := by ring
theorem scaleTag (q u v x : ℝ) (hq : 0<q) :
    0<2*u*(q^2*v)-(q*x)^2 ↔ 0<2*u*v-x^2 := by
  rw [orderTag,mul_pos_iff_of_pos_left (sq_pos_of_pos hq)]
theorem resolution (c l n : ℝ) (h : l=c*n) (x : ℝ) :
    x*l=c*(x*n) := by rw [h]; ring
theorem cooling (x a b t : ℝ) (h : t≠0) :
    (x+t*a)/t-(x+t*b)/t=a-b := by field_simp; ring
theorem channel (p q a b s : ℝ) :
    p*(a+q*s)-q*(b+p*s)=p*a-q*b := by ring
end L377
#print axioms L377.shell
#print axioms L377.nullA
#print axioms L377.nullB
#print axioms L377.localCancellation
#print axioms L377.contrast
#print axioms L377.reciprocal
#print axioms L377.shellRecurrence
#print axioms L377.variance
#print axioms L377.gram
#print axioms L377.equality
#print axioms L377.pairGap
#print axioms L377.distanceGap
#print axioms L377.reciprocalVariance
#print axioms L377.displaced
#print axioms L377.lowerBranch
#print axioms L377.forceOnly
#print axioms L377.forceReading
#print axioms L377.oddLoads
#print axioms L377.shellWork
#print axioms L377.switch
#print axioms L377.optical
#print axioms L377.width
#print axioms L377.oscillator
#print axioms L377.aperture
#print axioms L377.nuisance
#print axioms L377.stored
#print axioms L377.projected
#print axioms L377.limitMix
#print axioms L377.exchange
#print axioms L377.connected
#print axioms L377.freeStrength
#print axioms L377.composite
#print axioms L377.clock
#print axioms L377.supported
#print axioms L377.quarks
#print axioms L377.species
#print axioms L377.minimal
#print axioms L377.conformal
#print axioms L377.ghost
#print axioms L377.vectorModes
#print axioms L377.modifiedGauge
#print axioms L377.countFreedom
#print axioms L377.spacing
#print axioms L377.cross
#print axioms L377.density
#print axioms L377.noSign
#print axioms L377.amplitudeFloor
#print axioms L377.scaleFreedom
#print axioms L377.units
#print axioms L377.markVariance
#print axioms L377.thermalCount
#print axioms L377.wrappedFloor
#print axioms L377.markFloor
#print axioms L377.graphCount
#print axioms L377.rankOne
#print axioms L377.orderTag
#print axioms L377.scaleTag
#print axioms L377.resolution
#print axioms L377.cooling
#print axioms L377.channel
