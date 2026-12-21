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
  <;> ring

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
  nlinarith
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
  <;> ring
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
  <;> ring
theorem forceReading (a u r : ℝ) : a*(1+r*u)-a=r*(a*u) := by ring
theorem oddLoads (a b d x y : ℝ) :
    (a+x)*(b+y)+a*b-(a+x)*b-a*(b+y)+d=x*y+d := by ring
theorem shellWork (a b d : ℝ) : ((a+d)-(b+d))=a-b := by ring
theorem switch (p q r s : ℝ) :
    (p-q)-(r-s)=(p-r)-(q-s) := by ring
theorem optical (k f r : ℝ) (hk : k≠0) :
    (k*f)*(r/k)=f*r := by field_simp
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
