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
    -m^2*r*Real.exp (-m*r)/r = -m^2*Real.exp (-m*r) := by field_simp; ring
theorem redshift (m r : ℝ) (hm : 0 < m) (hr : 0 < r) :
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
theorem dilation (k m r : ℝ) (hk : k ≠ 0) : (m/k)*(k*r)=m*r := by field_simp; ring
theorem phaseTime (k w t : ℝ) (hk : k ≠ 0) : (w/k)*(k*t)=w*t := by field_simp; ring
theorem countDensity (k n v : ℝ) (hk : k ≠ 0) : n/k^4*(k^4*v)=n*v := by field_simp; ring
theorem resonant (a e r : ℝ) (h : e*(1+r)=a) (he : e ≠ 0) : a/e=1+r := by
  rw [div_eq_iff he,mul_comm,←h]
theorem restMean (a e r : ℝ) (ha : 2*a=2+r) (he : e*(1+r)=a) :
    2*a*e=a+e := by linarith [show 2*a*e=(2+r)*e by rw [ha]]
theorem massDefect (g e r q : ℝ) (h : (1+r)*e=g+r*q) :
    (1+r)*(e-g)=r*(q-g) := by linarith
theorem flux (a b t u : ℝ) :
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
-- Discrete Jacobi form. B is the index form and g is the free Green column.
theorem trialColumn {V : Type} [AddCommGroup V] (B : V → V → ℝ) (x g : V)
    (left : ∀ a b c, B (a-b) c = B a c - B b c)
    (right : ∀ a b c, B a (b-c) = B a b - B a c)
    (symm : ∀ a b, B a b = B b a) (pos : ∀ a, 0 ≤ B a a)
    (value : V → ℝ) (sol : ∀ a, B x a = value a)
    (k : ℝ) (free : B g g = value g - k) :
    value g + k ≤ value x := by
  have h := pos (x-g)
  rw [left,right,right,symm g x,sol,sol,free] at h
  linarith
theorem gridSquares (t h : ℝ) :
    (1-t)^2*(t^3/3+h*t^2/2+h^2*t/6)+
    t^2*((1-t)^3/3-h*(1-t)^2/2+h^2*(1-t)/6)
    = (t*(1-t))^2/3+h^2*t*(1-t)/6 := by ring
theorem powerSum (n : ℕ) :
    6*(∑ i ∈ range (n+1), (i:ℝ)^2)=(n:ℝ)*(n+1)*(2*n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih]
    push_cast
    ring
theorem jacobiColumn (h t p z : ℝ) (hh : 0 ≤ h) (ht : 0 ≤ t*(1-t))
    (hz : z=(t*(1-t))^2/3+h^2*t*(1-t)/6) :
    h*(t*(1-t)*p)^2 ≤ 3*h*p^2*z := by
  rw [hz]
  nlinarith only [mul_nonneg (mul_nonneg (pow_nonneg hh 3) (sq_nonneg p)) ht]
theorem gridBound (s : Finset ℕ) (y b z f : ℕ → ℝ) (w : ℕ → ℕ → ℝ)
    (h I : ℝ)
    (trial : ∀ i ∈ s, b i + ∑ j ∈ s, w i j ≤ y i)
    (cols : ∀ j ∈ s, (z j)^2 ≤ ∑ i ∈ s, w i j)
    (flat : ∑ i ∈ s, b i = 1-h^2)
    (cost : ∑ i ∈ s, (f i)^2 ≤ I) :
    (∑ i ∈ s, f i*z i)^2 ≤ I*((∑ i ∈ s, y i)+h^2-1) := by
  have a := sum_le_sum trial
  rw [sum_add_distrib, flat, sum_comm] at a
  have d : ∑ i ∈ s, (z i)^2 ≤ (∑ i ∈ s, y i)+h^2-1 := by
    linarith [sum_le_sum cols]
  have p : 0 ≤ ∑ i ∈ s, (f i)^2 := sum_nonneg (fun i _ => sq_nonneg _)
  have q : 0 ≤ ∑ i ∈ s, (z i)^2 := sum_nonneg (fun i _ => sq_nonneg _)
  exact (sum_mul_sq_le_sq_mul_sq s f z).trans (mul_le_mul cost d q (p.trans cost))
theorem stepError (x y h k q : ℝ) (hq : q < 1) (hy : y ≤ k*h) (hx : x ≤ q*x+y) :
    x ≤ k*h/(1-q) := by
  rw [le_div_iff₀ (sub_pos.mpr hq)]
  linarith
theorem affineLimit (a b c t : ℝ) (h : t ≠ 0) :
    ((a+b*t)-(a+c*t))/t=b-c := by field_simp; ring
theorem birth (p a t : ℝ) :
    p*(1+t*a*(1-p))+(1-p)*(1-t*a*p)=1 := by ring
theorem tilt (p a t : ℝ) :
    p*(1+t*a*(1-p))-p=t*(a*p*(1-p)) := by ring
theorem normalized (a p : ℝ) :
    p*(a*(1-p))+(1-p)*(-a*p)=0 := by ring
theorem reciprocalMark (a p : ℝ) :
    p*(1-p)*a=a*p*(1-p) := by ring
theorem crossResponse (a b p : ℝ) (ha : a ≠ b) (hp : 0 < p) (hq : p < 1) :
    a*p*(1-p) ≠ b*p*(1-p) :=
  fun h => ha (mul_right_cancel₀ hp.ne' (mul_right_cancel₀ (sub_pos.mpr hq).ne' h))
theorem aligned (a b c d s : ℝ) :
    (a*c+s*a*c)*(b*d+s*b*d)=(a*d+s*a*d)*(b*c+s*b*c) := by ring
theorem screening (a b c d x : ℝ) :
    (a*c)*(b*d*x)-(a*d)*(b*c)=a*b*c*d*(x-1) := by ring
theorem twoMediators (a b c d u v p q : ℝ) :
    (a*c+u*p)*(b*d+v*q)-(a*d+u*q)*(b*c+v*p)=(a*v-b*u)*(c*q-d*p) := by ring
theorem driftMimic (a b c d k : ℝ) :
    a*c+k*a*d=a*(c+k*d) ∧ b*c+k*b*d=b*(c+k*d) := by constructor <;> ring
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
#print axioms L375.trialColumn
#print axioms L375.gridSquares
#print axioms L375.powerSum
#print axioms L375.jacobiColumn
#print axioms L375.gridBound
#print axioms L375.stepError
#print axioms L375.affineLimit
#print axioms L375.birth
#print axioms L375.tilt
#print axioms L375.normalized
#print axioms L375.reciprocalMark
#print axioms L375.crossResponse
#print axioms L375.aligned
#print axioms L375.screening
#print axioms L375.twoMediators
#print axioms L375.driftMimic
