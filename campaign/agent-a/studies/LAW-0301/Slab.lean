import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
namespace Slab

theorem residue (k l p j : ℤ) :
 (2*k+p)*(2*k+p+2*(11-2*j))-(2*l+p)*(2*l+p+2*(10-2*j)) =
 4*(k^2-l^2+p*(k-l)+k*(11-2*j)-l*(10-2*j))+2*p := by ring
theorem period (n : ℤ) : 4*n+10=4*(n+2)+2 := by ring
theorem obstruction (m n : ℤ) : 4*m+2≠4*n := by omega
theorem telescope (s r : ℝ) (n : ℕ) : (s*r^n)*r=s*r^(n+1) := by ring
theorem geometric (s t : ℝ) (h : s*(t^2-1)=t^2) (u : 0<s) :
  t^2/s=t^2-1 := by
  rw [div_eq_iff u.ne']; nlinarith
theorem target (x y c : ℝ) (d : 0 < x) (bound : x^2*y ≤ c^2) :
  y ≤ (c/x)^2 := by
  rw [div_pow, le_div_iff₀ (pow_pos d 2)]; rwa [mul_comm] at bound
theorem moment (w s c a b : ℝ) (h : (w-s)^2*a=c^2*b) (m : w≠s) :
  a=c^2*b/(w-s)^2 := by
  rw [eq_div_iff (pow_ne_zero 2 (sub_ne_zero.mpr m))]; rwa [mul_comm]
theorem invisible (w r b a c : ℝ) (h : w^2*a=c^2*b) (e : w^2≤r^2)
  (k : 0≤a) : c^2*b≤r^2*a := by rw [←h]; exact mul_le_mul_of_nonneg_right e k
theorem dress (M S d w p c : ℝ) (hp : 0<d) (hw : 0<w)
 (h : S ≤ c*M/d/w) (r : p ≤ c/d+S) : p ≤ c/d*(1+M/w) := by
  calc
    _ ≤ c/d + c*M/d/w := by linarith
    _ = _ := by field_simp; ring
theorem cube (x y z : ℝ) (a : x^2≤(1/40:ℝ)^2) (b : y^2≤(1/40:ℝ)^2)
 (c : z^2≤(1/40:ℝ)^2) : x^2+y^2+z^2<(1/20:ℝ)^2 := by linarith
theorem eliminated (l d z w : ℝ) (h : 0<d+z) :
 (z-16*l^2/(d+z)-l^4*w/(d+z)^2)*(d+z)^2 =
 z*(d+z)^2-16*l^2*(d+z)-l^4*w := by field_simp; ring
theorem monotone (x y l d : ℝ) (h : 0<d+x) (k : 0<d+y) :
 (x-16*l^2/(d+x))-(y-16*l^2/(d+y)) =
 (x-y)*(1+16*l^2/((d+x)*(d+y))) := by field_simp; ring
theorem enclose (D l L H f b : ℝ) (a : L*l^4≤f)
 (c : f≤H*l^4) (d : D≤f) (e : f≤b*D) (hb : 0<b) :
 L/b*l^4≤D ∧ D≤H*l^4 := by
  constructor
  · rw [div_mul_eq_mul_div, div_le_iff₀ hb]; linarith
  · linarith
theorem double (x y : ℝ) : (x+y)^2-x^2-y^2=2*x*y := by ring
theorem ray (u v : ℝ) (c : v≤8*u) :
 v-u^2≤u*(8-u) := by linarith
theorem cross : (64:ℚ)*63/4/4/29=252/29 := by norm_num
theorem momentMix (a b x y : ℝ) (p : a≠0) (q : b≠0) :
 ((a+b)*(x+y)-(a*x+b*y))/(a*b) = x/a+y/b := by field_simp; ring
theorem top (x y u : ℝ) (a : u≤8) (b : 0≤y) : x+y*u≤x+8*y := by
  nlinarith [mul_nonneg b (sub_nonneg.mpr a)]
theorem score (v n c : ℝ) (p : 0<n)
 (h : ∀ t : ℝ, 0≤v-2*t*c+t^2*n) : c^2≤v*n := by
  have b := h (c/n)
  have eq : (v-2*(c/n)*c+(c/n)^2*n)*n = v*n-c^2 := by field_simp; ring
  linarith [mul_nonneg b p.le]
theorem finiteScore {ι : Type} (F : Finset ι) (p x y : ι → ℝ)
 (hp : ∀ i, 0≤p i) (hn : 0<∑ i ∈ F,p i*(y i)^2) :
 (∑ i ∈ F,p i*x i*y i)^2 ≤ (∑ i ∈ F,p i*(x i)^2)*(∑ i ∈ F,p i*(y i)^2) := by
  apply score _ _ _ hn
  intro t
  rw [Finset.mul_sum,Finset.mul_sum,←Finset.sum_sub_distrib,←Finset.sum_add_distrib]
  apply Finset.sum_nonneg
  intro i _
  have h := mul_nonneg (hp i) (sq_nonneg (x i-t*y i))
  nlinarith
theorem poisson (v n c : ℝ) (p : 0<n) (h : c^2≤v*n) : (c/n)^2≤v/n := by
  rw [div_pow, div_le_div_iff₀ (pow_pos p 2) p]
  nlinarith [mul_le_mul_of_nonneg_right h p.le]
theorem transfer (v r : ℝ) (a : 0<r) (h : r^2≤v) : 1≤v/r^2 :=
  (one_le_div (pow_pos a 2)).mpr h
theorem occupied (p q : ℝ) (h : p+q=1) : p-p^2=p*q := by linear_combination -p * h
theorem age (x : ℝ) : 2*x-1-x^2= -(1-x)^2 := by ring
theorem opposite (q h : ℝ) (p : 0<q+h) (a : q<h) : (q-h)/(q+h)<0 :=
 div_neg_of_neg_of_pos (sub_neg.mpr a) p
theorem split (x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y := by ring
end Slab
#print axioms Slab.residue
#print axioms Slab.period
#print axioms Slab.obstruction
#print axioms Slab.telescope
#print axioms Slab.geometric
#print axioms Slab.target
#print axioms Slab.moment
#print axioms Slab.invisible
#print axioms Slab.dress
#print axioms Slab.cube
#print axioms Slab.eliminated
#print axioms Slab.monotone
#print axioms Slab.enclose
#print axioms Slab.double
#print axioms Slab.ray
#print axioms Slab.cross
#print axioms Slab.momentMix
#print axioms Slab.top
#print axioms Slab.score
#print axioms Slab.finiteScore
#print axioms Slab.poisson
#print axioms Slab.transfer
#print axioms Slab.occupied
#print axioms Slab.age
#print axioms Slab.opposite
#print axioms Slab.split
