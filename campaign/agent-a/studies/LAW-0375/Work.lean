import Mathlib
noncomputable section
namespace L375
open Finset

-- s = r²/2, y = r² F. A positive multiple of the slope difference.
def bend (p q r a b c : ℝ) := (q-p)*(c-b)-(r-q)*(b-a)
theorem remove (p q r a b c g w : ℝ) :
    bend p q r (a+g+w*p) (b+g+w*q) (c+g+w*r) = bend p q r a b c := by
  unfold bend; ring
theorem slope (p q r a b c : ℝ) (hp : p<q) (hq : q<r) :
    0 < bend p q r a b c ↔ (b-a)/(q-p)<(c-b)/(r-q) := by
  rw [div_lt_div_iff₀ (sub_pos.mpr hp) (sub_pos.mpr hq)]
  unfold bend
  constructor <;> intro h <;> linarith
theorem fifth (p q r a b c d : ℝ) (h : p ≠ q) (eq : bend p q r a b c=d) :
    c=b+(d+(r-q)*(b-a))/(q-p) := by
  have hn : q-p ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  rw [←eq]
  unfold bend
  field_simp
  ring
theorem twoDerivs (m r : ℝ) :
    HasDerivAt (fun t => (1+m*t)*Real.exp (-m*t)) (-m^2*r*Real.exp (-m*r)) r := by
  convert ((hasDerivAt_const r (1:ℝ)).add ((hasDerivAt_id' r).const_mul m)).mul
    ((hasDerivAt_id' r).const_mul (-m)).exp using 1
  ring
theorem curvature (m r : ℝ) :
    HasDerivAt (fun t => -m^2*Real.exp (-m*t)) (m^3*Real.exp (-m*r)) r := by
  convert (((hasDerivAt_id' r).const_mul (-m)).exp.const_mul (-m^2)) using 1
  ring
theorem firstStep (m r : ℝ) (hr : r ≠ 0) :
    -m^2*r*Real.exp (-m*r)/r = -m^2*Real.exp (-m*r) := by field_simp
theorem redshift (m r : ℝ) (hm : 0<m) (hr : 0<r) :
    0 < m^3*Real.exp (-m*r)/r := by positivity

-- A tangent separates an entire positive spectral distribution.
theorem mixture (s : Finset ℕ) (w u v : ℕ → ℝ) (a b t : ℝ)
    (norm : ∑ i ∈ s, w i = 1) (fit : ∑ i ∈ s, w i * u i = a) :
    ∑ i ∈ s, w i*(v i-b-t*(u i-a)) = (∑ i ∈ s, w i*v i)-b := by
  simp_rw [show ∀ i, w i*(v i-b-t*(u i-a)) =
    w i*v i-w i*b-t*(w i*u i-w i*a) by intro i; ring]
  rw [sum_sub_distrib, sum_sub_distrib, ←sum_mul, ←mul_sum, sum_sub_distrib,
      ←sum_mul, norm, fit]
  ring
theorem concentration (s : Finset ℕ) (w gap : ℕ → ℝ) (out : Finset ℕ)
    (sub : out ⊆ s) (g : ℝ) (hg : 0<g)
    (weights : ∀ i ∈ s, 0 ≤ w i) (support : ∀ i ∈ s, 0 ≤ gap i)
    (tail : ∀ i ∈ out, g ≤ gap i) :
    ∑ i ∈ out, w i ≤ (∑ i ∈ s, w i * gap i)/g := by
  rw [le_div_iff₀ hg, sum_mul]
  exact (sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (tail i hi)
    (weights i (sub hi)))).trans (sum_le_sum_of_subset_of_nonneg sub
    (fun i hi _ => mul_nonneg (weights i hi) (support i hi)))
theorem equality (s : Finset ℕ) (w gap : ℕ → ℝ)
    (weights : ∀ i ∈ s, 0 < w i) (support : ∀ i ∈ s, 0 ≤ gap i)
    (eq : ∑ i ∈ s, w i * gap i = 0) :
    ∀ i ∈ s, gap i = 0 := by
  have hn : ∀ i ∈ s, 0 ≤ w i * gap i :=
    fun i hi => mul_nonneg (weights i hi).le (support i hi)
  intro i hi
  exact (mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hn).mp eq i hi)).resolve_left
    (weights i hi).ne'
theorem wedge (a b c d x y : ℝ) :
    (x*a^2+y*c^2)*(x*b^2+y*d^2)-(x*a*b+y*c*d)^2=x*y*(a*d-b*c)^2 := by ring
theorem transfer (a b c f : ℝ) :
    (f*a*a)*(f*b*c)=(f*a*b)*(f*a*c) := by ring
theorem invert (x y z t : ℝ) (h : x ≠ 0) (ht : x*t=y*z) : t=y*z/x := by
  rw [eq_div_iff h,mul_comm,ht]
theorem massBlind (a b c d f : ℝ) :
    (f*a*c)*(f*b*d)-(f*a*d)*(f*b*c)=0 := by ring
theorem gain (a b c d x y z t : ℝ) :
    (x*a*z)*(y*d*t)-(x*b*t)*(y*c*z)=x*y*z*t*(a*d-b*c) := by ring
theorem mixed (p q u v : ℝ) (hu : u<p) (hv : p<v) (hp : 0<q) :
    0<q*(p-u)*(v-p) := by exact mul_pos (mul_pos hp (sub_pos.mpr hu)) (sub_pos.mpr hv)
theorem dilation (k m r : ℝ) (hk : k ≠ 0) : (m/k)*(k*r)=m*r := by field_simp
theorem phaseTime (k w t : ℝ) (hk : k ≠ 0) : (w/k)*(k*t)=w*t := by field_simp
theorem countDensity (k n v : ℝ) (hk : k ≠ 0) : n/k^4*(k^4*v)=n*v := by field_simp
theorem resonant (a e r : ℝ) (h : e*(1+r)=a) (he : e ≠ 0) : a/e=1+r := by
  rw [div_eq_iff he,mul_comm,←h]
theorem restMean (a e r : ℝ) (ha : 2*a=2+r) (he : e*(1+r)=a) :
    2*a*e=a+e := by nlinarith
theorem massDefect (g e r q : ℝ) (h : (1+r)*e=g+r*q) :
    (1+r)*(e-g)=r*(q-g) := by linarith
theorem flux (a b c t u : ℝ) :
    (a*t+b)-(a*u+b)=a*(t-u) := by ring
theorem pole (a b x y z : ℝ) :
    ((a*x+b)-(a*y+b))*(z-y)=((a*z+b)-(a*y+b))*(x-y) := by ring
theorem jensen (v k e : ℝ) (he : 0<e) (h : e ≤ v-k) :
    2*v- e ≤ v^2/e ∧ v+k ≤ v^2/e := by
  rw [le_div_iff₀ he,le_div_iff₀ he]
  constructor <;> nlinarith [sq_nonneg (v-e),mul_le_mul_of_nonneg_right h he.le]
theorem strengthened (f x : ℝ) (hf : 0<f) (h : 1 ≤ f*(1-x)) :
    x ≤ 1-1/f := by
  rw [le_sub_comm, div_le_iff₀ hf,mul_comm]
  exact h
theorem reciprocal (a b c d s : ℝ) :
    ((c-a)+(d-b)-((d-a)-s)-((c-b)-s))/2=s := by ring
theorem thermal (m q s : ℝ) : (m+q*s)-m=q*s := by ring
end L375
#print axioms L375.remove
#print axioms L375.slope
#print axioms L375.fifth
#print axioms L375.twoDerivs
#print axioms L375.curvature
#print axioms L375.firstStep
#print axioms L375.redshift
#print axioms L375.mixture
#print axioms L375.concentration
#print axioms L375.equality
#print axioms L375.wedge
#print axioms L375.transfer
#print axioms L375.invert
#print axioms L375.massBlind
#print axioms L375.gain
#print axioms L375.mixed
#print axioms L375.dilation
#print axioms L375.phaseTime
#print axioms L375.countDensity
#print axioms L375.resonant
#print axioms L375.restMean
#print axioms L375.massDefect
#print axioms L375.flux
#print axioms L375.pole
#print axioms L375.jensen
#print axioms L375.strengthened
#print axioms L375.reciprocal
#print axioms L375.thermal
