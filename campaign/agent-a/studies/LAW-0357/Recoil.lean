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
    d*(a/d)+e*(b/e)-f*((a+b)/f)=0 := by field_simp;ring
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
  field_simp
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
