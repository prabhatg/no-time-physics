import Mathlib
namespace R357
open Finset
noncomputable section

def tr (v k : ℝ) := (1+k^2)*(1+v)-2*k+1
theorem kinetic (a b k : ℝ) :
    a^2-2*k*a*b+(1+k^2)*b^2=(a-k*b)^2+b^2 := by ring
theorem positive (a b k : ℝ) (h : a≠0 ∨ b≠0) :
    0 < (a-k*b)^2+b^2 := by
  by_cases e : b=0
  · rw [e];simpa using sq_pos_of_ne_zero (h.resolve_right (not_not.mpr e))
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero e)
theorem det (v k z : ℝ) :
    (1+v-z)*(1-(1+k^2)*z)-(-1+k*z)^2 = z^2-tr v k*z+v := by
  unfold tr;ring
theorem roots (l u t v : ℝ) (a : l+u=t) (b : l*u=v) (z : ℝ) :
    (z-l)*(z-u)=z^2-t*z+v := by rw [← a,← b]; ring
theorem mirror (v k j : ℝ) (h : (k+j)*(1+v)=2) : tr v k=tr v j := by
  unfold tr
  linear_combination (k-j)*h
theorem branches (v k j : ℝ) (h : tr v k=tr v j) :
    k=j ∨ (k+j)*(1+v)=2 := by
  have t : (k-j)*((k+j)*(1+v)-2)=0 := by
    unfold tr at h;linear_combination h
  exact (mul_eq_zero.mp t).imp sub_eq_zero.mp sub_eq_zero.mp
theorem residues (l u k a b : ℝ)
    (ha : a*(u-l)=1-(1+k^2)*l) (hb : b*(u-l)=(1+k^2)*u-1)
    (h : u≠l) : a+b=1+k^2 ∧ u*a+l*b=1 := by
  constructor
  · apply mul_right_cancel₀ (sub_ne_zero.mpr h)
    linear_combination ha+hb
  · apply mul_right_cancel₀ (sub_ne_zero.mpr h)
    linear_combination u*ha+l*hb
theorem cubicRank (v a b : ℝ) : (v*a^2)*(v*b^2)=(v*a*b)^2 := by ring
theorem crossCost (t a b : ℝ) :
    (t*a^2)*(t*b^2)-(t*a*b+1)^2= -2*t*a*b-1 := by ring
theorem poleMix (k : ℝ) : 0 < 1+k^2-k := by nlinarith [sq_nonneg (k-1/2)]
theorem heavy (v k : ℝ) (hv : 0<v) : 1<tr v k-v := by
  unfold tr
  by_cases h : k=0
  · subst k; linarith
  · nlinarith [sq_nonneg (k-1),mul_pos hv (sq_pos_of_ne_zero h)]

theorem twoBody (m a b : ℝ) :
    (m^2+a^2-b^2)^2-4*m^2*a^2 =
      (m^2-(a+b)^2)*(m^2-(a-b)^2) := by ring
theorem energy (m a b : ℝ) (h : m≠0) :
    (m^2+a^2-b^2)/(2*m)+(m^2+b^2-a^2)/(2*m)=m := by field_simp;ring
theorem nullDen (e p t : ℝ) (he : |p|<e) (ht : |t|≤1) : 0<e-p*t := by
  have a : |p*t|≤|p| := by rw [abs_mul]; exact mul_le_of_le_one_right (abs_nonneg _) ht
  linarith [le_abs_self (p*t)]
theorem chargeWard (d e q : ℝ) (a : d≠0) (b : e≠0) :
    d*(q/d)+e*((-q)/e)=0 := by field_simp;ring
theorem tensorWard (d e f a b : ℝ) (h : d≠0) (i : e≠0) (j : f≠0) :
    d*(a/d)+e*(b/e)-f*((a+b)/f)=0 := by field_simp
theorem pair (p : ℂ) (d e : ℂ) :
    p^2/d+(-p)^2/e=p*(p/d-(-p)/e) := by simp only [div_eq_mul_inv];ring
theorem spin (x y u v : ℝ) :
    (x^2-y^2)*(u+v)=x*(x*u+x*v)-y*(y*u+y*v) ∧
    2*x*y*(u+v)=x*(y*u+y*v)+y*(x*u+x*v) := by constructor <;> ring
theorem ratio (p d e : ℂ) (hp : p≠0) (hd : d≠0) (he : e≠0) (s : d+e≠0) :
    (p^2/d+p^2/e)/(p/d+p/e)^2=d*e/(d+e) := by
  have a : p/d+p/e=p*(d+e)/(d*e) := by field_simp;ring
  have b : p^2/d+p^2/e=p^2*(d+e)/(d*e) := by field_simp;ring
  rw [a,b]
  field_simp;ring
theorem anglePolynomial (e f p c : ℝ) :
    (e-p*c)*(f+p*c)=e*f+p*(e-f)*c-p^2*c^2 := by ring
theorem opposite (e f p c : ℝ) :
    (e-p*c)*(f+p*c)-(e+p*c)*(f-p*c)=2*p*(e-f)*c := by ring
theorem secondDifference (e f p c : ℝ) :
    (e-p*c)*(f+p*c)+(e+p*c)*(f-p*c)-2*e*f= -2*p^2*c^2 := by ring
theorem spinParity (p q : ℂ) : (-p)*(-q)=p*q := by ring

-- Light-front decomposition of a missing future-directed packet.
theorem causal (e x y z : ℝ) (h : x^2+y^2+z^2≤e^2) :
    x^2+y^2≤(e+z)*(e-z) := by nlinarith
theorem budget (e x y z : ℝ) :
   (e-z)*(e+z)-(x^2+y^2)=e^2-(x^2+y^2+z^2) := by ring
variable {ι : Type} [Fintype ι]
theorem center (l z : ι → ℂ) (m : ℂ) (h : ∑ i,l i*z i=(∑ i,l i)*m) :
    ∑ i,l i*(z i-m)^2=(∑ i,l i*z i^2)-(∑ i,l i)*m^2 := by
  have a : ∀ i, l i*(z i-m)^2=l i*z i^2-l i*z i*(2*m)+l i*m^2 := by
    intro i;ring
  simp_rw [a]
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.sum_mul,← Finset.sum_mul,h]
  ring
theorem disk (l z : ι → ℂ) (m : ℂ) (h : ∑ i,l i*z i=(∑ i,l i)*m) :
    ‖(∑ i,l i*z i^2)-(∑ i,l i)*m^2‖ ≤ ∑ i, ‖l i‖*‖z i-m‖^2 := by
  rw [← center l z m h]
  convert norm_sum_le univ (fun i => l i*(z i-m)^2) using 1
  simp only [norm_mul,norm_pow]
theorem spread (l x : ι → ℝ) (m : ℝ) (h : ∑ i,l i*x i=(∑ i,l i)*m) :
    ∑ i,l i*(x i-m)^2=(∑ i,l i*x i^2)-(∑ i,l i)*m^2 := by
  have a : ∀ i, l i*(x i-m)^2=l i*x i^2-l i*x i*(2*m)+l i*m^2 := by
    intro i;ring
  simp_rw [a]
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.sum_mul,← Finset.sum_mul,h]
  ring
theorem boundaryPair (m v : ℂ) : ((m+v)^2+(m-v)^2)/2=m^2+v^2 := by ring
theorem exactZero (w : ℂ) (h : ‖w‖≤0) : w=0 := norm_le_zero_iff.mp h
theorem signGate (x r d : ℝ) (b : |d|≤r) (h : r<x) : 0<x+d := by
  linarith [(abs_le.mp b).1]
theorem tail (w g x y : ℝ) (h : 0≤w) (b : w≤g) :
    w*|x*y|≤g*(x^2+y^2)/2 := by
  have t : |x*y|≤(x^2+y^2)/2 := by
    rw [abs_le];constructor <;> nlinarith [sq_nonneg (x-y),sq_nonneg (x+y)]
  nlinarith [mul_le_mul_of_nonneg_left t h,
    mul_le_mul_of_nonneg_right b (show 0≤x^2+y^2 by positivity)]
theorem invariant (t x : ℝ) : (t-x)*(t+x)=t^2-x^2 := by ring
theorem duration (t x a : ℝ) :
    (a*t)^2-(a*x)^2=a^2*(t^2-x^2) := by ring
theorem edgeWork (a b u v : ℝ) :
   (a-b)*(u-v)=(a-b)*u+(b-a)*v := by ring
theorem continuity (e f g a b : ℝ) (h : e-f=a-b) (k : f-g=b) : e-g=a := by linarith
theorem completed (x y z : ℝ) : x*(y-z)+y*(z-x)+z*(x-y)=0 := by ring
section Intensity
open MeasureTheory
variable {U W : Type} [MeasurableSpace U] [MeasurableSpace W]
def prob (v : ℝ) (k : ℕ) := Real.exp (-v)*v^k/(Nat.factorial k : ℝ)
theorem pushIntensity (μ : Measure U) (f : U → W) (hf : Measurable f)
    (s : Set W) (hs : MeasurableSet s) :
    (μ.map f) s = μ (f ⁻¹' s) := Measure.map_apply hf hs
theorem jointLaw (μ : Measure U) (f : U → W) (hf : Measurable f)
    (s : ι → Set W) (hs : ∀ i, MeasurableSet (s i)) (k : ι → ℕ) :
    ∏ i, prob (((μ.map f) (s i)).toReal) (k i)
    = ∏ i, prob ((μ (f ⁻¹' (s i))).toReal) (k i) := by
  apply Finset.prod_congr rfl
  intro i _
  rw [pushIntensity μ f hf _ (hs i)]
end Intensity

def pairGate (w : ι → ℝ) (g : ι → ι → ℝ) :=
  ∑ i, ∑ j, w i * w j * g i j
theorem gateCov (e : ι ≃ ι) (w v : ι → ℝ) (g h : ι → ι → ℝ)
    (m : ∀ i, v (e i)=w i) (k : ∀ i j, h (e i) (e j)=g i j) :
    pairGate w g = pairGate v h := by
  unfold pairGate
  apply Fintype.sum_equiv e
  intro i
  apply Fintype.sum_equiv e
  intro j
  rw [m,m,k]
theorem gateAction (u v r s c : ℝ) (h : r=s) (g : u=v) :
    Real.exp (-u)*r*c/2=Real.exp (-v)*s*c/2 := by rw [h,g]
omit [Fintype ι] in
theorem meanWard (A : ι → ℝ → ℝ) (div force : ι → ℝ)
    (cov : ∀ i t, A i t=A i 0)
    (der : ∀ i, HasDerivAt (A i) (div i+force i) 0) (i : ι) :
    div i= -force i := by
  have k : A i = fun _ => A i 0 := funext (cov i)
  have m : div i+force i=0 := (der i).unique (k.symm ▸ hasDerivAt_const (0:ℝ) (A i 0))
  linarith
theorem weakDiv (d f : ι → ℝ) [DecidableEq ι]
    (h : ∀ v : ι → ℝ, ∑ i, v i*(d i+f i)=0) (j : ι) (h0 : f j=0) :
    d j=0 := by
  have a := h (fun i => if i=j then 1 else 0)
  simpa [ite_mul,h0] using a

theorem anneal (p w : ℝ) : (1-p)*1+p*w=1+(w-1)*p := by ring
theorem secondContact (a b w : ℝ) :
    (w*a)^2+w*b = w*(b+w*a^2) := by ring
theorem meanNotVariance (z s m : ℝ) :
    (s+2*z*m+z^2)-(m+z)^2=s-m^2 := by ring
theorem ttnull (a b : ℝ) (h : a=b) : a-b=0 := sub_eq_zero.mpr h
theorem matchedWave (x w r : ℝ) :
    x + r*(w^2-1) = x + r*w^2-r := by ring
theorem scaleLaw (n c l : ℝ) : n*(c*l^4)=c*n*l^4 := by ring
theorem areaScale (n c l : ℝ) (h : n*l^4=1) :
    n*(c*l^4)=c := by rw [scaleLaw,mul_assoc,h,mul_one]
theorem independent (a b p : ℝ) :
    (1-p)^2=1-2*p+p^2 ∧ (a-b)^2=(a+b)^2-4*a*b := by constructor <;>ring
theorem rare (u v : ℝ) : (u+v)^2-(u^2+2*u*v)=v^2 := by ring
theorem nearEcho (v t : ℝ) : (t-t*v)*(t+t*v)=t^2*(1-v^2) := by ring
theorem rigidity (x y t : ℝ) (h : t≠0) (e : t*x=t*y) : x=y := mul_left_cancel₀ h e
theorem countVar (n p : ℝ) (h : n≠0) :
    n*(p-p^2)/n^2=p*(1-p)/n := by field_simp;ring
-- A relabelled gated population including a volume-dependent occupancy weight.
def Qgate (v cost : ℝ) (w : ι → ℝ) (g : ι → ι → ℝ) :=
  Real.exp (-v)*pairGate w g * cost/2

theorem gateWard (e : ℝ → ι ≃ ι) (v : ℝ → ℝ) (cost : ℝ)
    (w : ℝ → ι → ℝ) (g : ℝ → ι → ι → ℝ)
    (vol : ∀ t, v t=v 0)
    (mass : ∀ t i, w t (e t i)=w 0 i)
    (order : ∀ t i j, g t (e t i) (e t j)=g 0 i j)
    (d b : ℝ) (hd : HasDerivAt (fun t => Qgate (v t) cost (w t) (g t)) (d+b) 0) :
    d = -b := by
  have h : (fun t => Qgate (v t) cost (w t) (g t)) =
      (fun _ : ℝ => Qgate (v 0) cost (w 0) (g 0)) := by
    funext t
    unfold Qgate
    rw [vol t,gateCov (e t) (w 0) (w t) (g 0) (g t) (mass t) (order t)]
  rw [h] at hd
  have k := hd.unique (hasDerivAt_const (0:ℝ) (Qgate (v 0) cost (w 0) (g 0)))
  linarith
theorem coneInverse (x y : ℝ) :
    x^4-y^4=(x-y)*(x+y)*(x^2+y^2) := by ring
theorem smallGate (n t v : ℝ) :
    n*(t^2*(1-v^2))^2=n*t^4*(1-v)^2*(1+v)^2 := by ring
theorem remnant (x y : ℝ) :
    1-(1-x*y)^4=x*y*(4-6*x*y+4*(x*y)^2-(x*y)^3) := by ring
theorem widthRatio (p t r s : ℝ) (hp : p≠0) (hr : r≠0) :
    (2*t*(r*s))/(p*r^2)=2*t*s/(p*r) := by field_simp;ring
theorem softNull (x y a b : ℝ) :
    (x*a-y*b)^2+(x*b+y*a)^2=(x^2+y^2)*(a^2+b^2) := by ring
end
end R357
#print axioms R357.kinetic
#print axioms R357.positive
#print axioms R357.det
#print axioms R357.roots
#print axioms R357.mirror
#print axioms R357.branches
#print axioms R357.residues
#print axioms R357.cubicRank
#print axioms R357.crossCost
#print axioms R357.poleMix
#print axioms R357.heavy
#print axioms R357.twoBody
#print axioms R357.energy
#print axioms R357.nullDen
#print axioms R357.chargeWard
#print axioms R357.tensorWard
#print axioms R357.pair
#print axioms R357.spin
#print axioms R357.ratio
#print axioms R357.anglePolynomial
#print axioms R357.opposite
#print axioms R357.secondDifference
#print axioms R357.spinParity
#print axioms R357.causal
#print axioms R357.budget
#print axioms R357.center
#print axioms R357.disk
#print axioms R357.spread
#print axioms R357.boundaryPair
#print axioms R357.exactZero
#print axioms R357.signGate
#print axioms R357.tail
#print axioms R357.invariant
#print axioms R357.duration
#print axioms R357.edgeWork
#print axioms R357.continuity
#print axioms R357.completed
#print axioms R357.pushIntensity
#print axioms R357.jointLaw
#print axioms R357.gateCov
#print axioms R357.gateAction
#print axioms R357.meanWard
#print axioms R357.weakDiv
#print axioms R357.anneal
#print axioms R357.secondContact
#print axioms R357.meanNotVariance
#print axioms R357.ttnull
#print axioms R357.matchedWave
#print axioms R357.scaleLaw
#print axioms R357.areaScale
#print axioms R357.independent
#print axioms R357.rare
#print axioms R357.nearEcho
#print axioms R357.rigidity
#print axioms R357.countVar
#print axioms R357.gateWard
#print axioms R357.coneInverse
#print axioms R357.smallGate
#print axioms R357.remnant
#print axioms R357.widthRatio
#print axioms R357.softNull
