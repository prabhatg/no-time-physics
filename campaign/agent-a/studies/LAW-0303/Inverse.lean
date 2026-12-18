import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Inverse
theorem radialFlat (x : ℝ) (n : ℕ) : (x^4)^n*x^2=x^(4*n+2) := by
  rw [← pow_mul,pow_add]
theorem signedSide (x y : ℝ) (hx : x≠0) (h : x*y=0) : y=0 :=
  (mul_eq_zero.mp h).resolve_left hx
theorem finiteGap {ι : Type} (s : Finset ι) (p w : ι → ℝ) (j : ι)
    (hj : j ∈ s) (hp : ∀ i ∈ s, 0 ≤ p i * w i)
    (pos : 0 < p j * w j) : 0 < ∑ i ∈ s, p i*w i :=
  lt_of_lt_of_le pos (Finset.single_le_sum (f:=fun i => p i*w i) hp hj)
theorem annulus (m b r R : ℝ) (p : 0 < r) (q : 0 < m) (n : ℕ)
    (h : b/m < (R/r)^n) : b*r^n < m*R^n := by
  rw [div_pow,div_lt_div_iff₀ q (pow_pos p n)] at h
  rw [mul_comm m]; exact h
theorem momentConflict (inner outer low high : ℝ) (a : -low≤ inner)
    (b : high≤outer) (d : low<high) : inner+outer≠0 := by linarith
theorem cut (x y : ℝ) (h : y>0) : -y/(x^2+y^2)<0 := by
  exact div_neg_of_neg_of_pos (by linarith) (by positivity)
theorem stieltjes (s u v : ℝ) (h : v>0) : -v/((s+u)^2+v^2)<0 :=
  cut (s+u) v h
theorem positivity (D c z l : ℝ) (p : 0<c) (q : 0<l) :
    D+1/z<D+1/z+c*l := by linarith [mul_pos p q]
theorem cusp (v h M : ℝ) (p : 0<h) (a : M*h<v) : M<v/h := by
  rwa [lt_div_iff₀ p]
theorem poleSlope (s c U : ℝ) (h : 0<U) (j : U<s) (p : 0<c) :
    0 < 1/s^2+c*U/(s*(s-U)) := by
  have : 0<s := lt_trans h j
  have : 0<s-U := sub_pos.mpr j
  positivity
theorem coefficients (D a b m n : ℝ) (p : 0<D) (e : D^2*m=a)
    (f : D^2*n=b+a*D*m) : m=a/D^2 ∧ n=(b+a*D*m)/D^2 := by
  constructor
  · rw [eq_div_iff (by positivity)]; rwa [mul_comm]
  · rw [eq_div_iff (by positivity)]; rwa [mul_comm]
theorem matchIR (z d : ℝ) : (z-z^2*d)*(1+z*d)=z-z^3*d^2 := by ring
theorem hBD (u : ℝ) :
  1-9*u+8*u*(u+1)-4*u*(u+1)*(u+2)/3 = (1-2*u)*(1-u)*(1-2*u/3) := by ring
theorem multiplier (u : ℝ) :
  1+(u-1)*(2*u-3)=2*u^2-5*u+4 := by ring
theorem ir : (1+((2:ℝ)-1)*(2*2-3))=2 := by norm_num
theorem mellin (s : ℝ) : 2*(1-s/2)=2-s := by ring
theorem massMoment (s : ℝ) (_p : 0<s) : s*(1/s^2)=1/s := by
  field_simp
  ring
theorem curvature (h : ℝ) : 3*(-2*h^2)= -6*h^2 := by ring
theorem defect (d M C e o n : ℝ) (p : 0<n) (h : n*e≤M*o)
    (g : d*o≤C+M*e) (t : 0≤M) (q : 0<n*d-M^2) :
    o≤n*C/(n*d-M^2) := by
  rw [le_div_iff₀ q]
  nlinarith [mul_le_mul_of_nonneg_left h t,mul_le_mul_of_nonneg_left g p.le]
theorem localized (b w : ℝ) (p : b^2+w=1) (a : b^2≤5427/10000) :
    4573/10000≤w := by linarith
theorem adjacent (x y : ℝ) (h : (5856/10000:ℝ)≤x) (a : x-1/20≤y) :
    286/1000<y^2 := by nlinarith
theorem spectral (a b t : ℝ) (h : t^2*a=4*b) (p : 0<t) :
    a=4*b/t^2 := by rw [eq_div_iff (by positivity),mul_comm]; exact h
theorem rival (x y δ : ℝ) : (x+δ)-(y+δ)=x-y := by ring
theorem mask (a b : ℝ) : 2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by ring
theorem units (l n t : ℝ) (p : l≠0) : n/l^4*(l*t)^4=n*t^4 := by
  field_simp
  ring
end Inverse
#print axioms Inverse.radialFlat
#print axioms Inverse.signedSide
#print axioms Inverse.finiteGap
#print axioms Inverse.annulus
#print axioms Inverse.momentConflict
#print axioms Inverse.cut
#print axioms Inverse.stieltjes
#print axioms Inverse.positivity
#print axioms Inverse.cusp
#print axioms Inverse.poleSlope
#print axioms Inverse.coefficients
#print axioms Inverse.matchIR
#print axioms Inverse.hBD
#print axioms Inverse.multiplier
#print axioms Inverse.ir
#print axioms Inverse.mellin
#print axioms Inverse.massMoment
#print axioms Inverse.curvature
#print axioms Inverse.defect
#print axioms Inverse.localized
#print axioms Inverse.adjacent
#print axioms Inverse.spectral
#print axioms Inverse.rival
#print axioms Inverse.mask
#print axioms Inverse.units
