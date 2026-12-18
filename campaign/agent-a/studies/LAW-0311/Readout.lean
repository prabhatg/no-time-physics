import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Readout
open Finset
variable {ι : Type} [Fintype ι]

-- After whitening on the support, the matched vector z is an orthogonal projection.
def pair (x y : ι → ℝ) := ∑ i, x i * y i
theorem square (x : ι → ℝ) : 0 ≤ pair x x :=
  sum_nonneg fun _ _ => mul_self_nonneg _
theorem split (x z : ι → ℝ) (h : pair x z = pair z z) :
    pair (fun i => x i - z i) (fun i => x i - z i) = pair x x - pair z z := by
  have a : pair (fun i => x i - z i) (fun i => x i - z i)
      = pair x x - 2*pair x z + pair z z := by
    unfold pair
    rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl (fun i _ => by ring)
  rw [a,h]
  ring
theorem minimal (x z : ι → ℝ) (h : pair x z = pair z z) : pair z z ≤ pair x x := by
  have a := square (fun i => x i - z i)
  rw [split x z h] at a
  exact sub_nonneg.mp a
theorem optimal (x y : ι → ℝ) (p : 0 < pair y y) :
    pair x y ^ 2 ≤ pair x x * pair y y := by
  let a := pair x y
  let b := pair y y
  have h := square (fun i => b*x i - a*y i)
  have eq : pair (fun i => b*x i - a*y i) (fun i => b*x i - a*y i) =
      b^2 * pair x x - (2*a*b)*pair x y + a^2 * pair y y := by
    unfold pair
    simp only [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl (fun i _ => by ring)
  rw [eq] at h
  apply le_of_mul_le_mul_left _ p
  unfold a b at h
  linarith
theorem projectedDrive (u z g : ι → ℝ)
    (h : pair (fun i => u i - z i) g = 0) : pair u g = pair z g := by
  unfold pair at *
  simp only [sub_mul, sum_sub_distrib] at h
  exact sub_eq_zero.mp h
theorem cost (A B e : ℝ) (p : 0<A) (q : 0<B) (w : ℝ)
    (h : w^2 ≤ 4*A*B) (d : e = w^2/(4*A*B)) : 0≤e ∧ e≤1 := by
  rw [d]
  exact ⟨div_nonneg (sq_nonneg _) (by positivity), (div_le_one (by positivity)).mpr h⟩
theorem pure (a b g : ℝ) (h : 2*a=g) (k : a=b) : g^2=4*a*b := by
  rw [← h, ← k]
  ring
-- Matrix-free polar saturation: O commutes with V, O² = -I on support, J=2VO.
theorem polar {E : Type} (O V J : E → E) (inner : E → E → ℝ)
    (comm : ∀ x, V (O x) = O (V x))
    (iso : ∀ x y, inner (O x) (O y) = inner x y)
    (resp : ∀ x y, inner y (J x) = 2*inner y (V (O x))) (f : E) :
    inner (O f) (J f) ^ 2 = 4 * inner f (V f) * inner (O f) (V (O f)) := by
  rw [resp, comm, iso]
  ring
omit [Fintype ι] in
theorem localize (P : ι → Prop) [DecidablePred P] (x : ι → ℝ)
    (h : ∀ i, P i → x i = 0) (i : ι) : (if P i then 0 else x i) = x i := by
  by_cases a : P i
  · simp [a,h i a]
  · simp [a]
theorem helstrom (s r : ℝ) (h : s^2 = 1-r) :
    r/4 ≤ (1-s)/2 ∧ ((1-s)/2)*(1+s)=r/2 := by
  constructor <;> nlinarith [sq_nonneg (1-s)]
theorem blockRoot (z : ℝ) :
    (z^2+1+z)^2+1=(z^2+2+2*z)*(z^2+1) ∧
    (z^2+1+z)+(1+z)=z^2+2+2*z ∧
    1+(1+z)^2=z^2+2+2*z := by
  constructor
  · ring
  constructor <;> ring
theorem hidden (z : ℝ) (p : 1 ≤ z) :
    1/(9*z) ≤ (z^2+2+2*z)/((z^2+1+z)*(z+2)) ∧
    (z^2+2+2*z)/((z^2+1+z)*(z+2)) ≤ 5/z := by
  have a : 0 < z := by linarith
  have b := mul_nonneg (sq_nonneg z) (sub_nonneg.mpr p)
  constructor
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
theorem blind (x y z : ℝ) (h : z^2=x^2+y^2+z^2)
    (p : z≠0) : 5*(x+z)^2 < 3*(3*x^2+2*x*z+2*z^2+2*y^2) := by
  have a : x=0 := by nlinarith [sq_nonneg x,sq_nonneg y]
  rw [a]
  nlinarith [sq_pos_of_ne_zero p,sq_nonneg y]
theorem normCut (e x y t : ℝ) (h : |e| ≤ t*x*y) (p : 0≤x)
    (q : 0≤t) (u : ℝ) (a : x≤u) (b : y≤u) : |e| ≤ t*u*u := by
  have l : 0≤u := le_trans p a
  exact h.trans ((mul_le_mul_of_nonneg_left b (mul_nonneg q p)).trans
    (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left a q) l))
theorem budget (m : ℝ) : (4*m*(64*m^3))^3=(64*m^3)^4 := by ring
theorem edgeRank (p t v : ℝ) (h : 2*p*t^2 ≤ v) (d : 0<p) : t^2 ≤ v/(2*p) :=
  (le_div_iff₀ (by positivity)).mpr (by linarith)
theorem compact (p b : ℝ) (h : p>2) (k : 0<b) : 0 < (2*(p-1)*b*(p-5/4)) := by
  have a : 0<p-1 := by linarith
  have g : 0<p-5/4 := by linarith
  positivity
theorem slope (x b t : ℝ) (p : 0≤t-b) (h : x ≤ 6*(t-b)) :
    max 0 x ≤ 6*(t-b) := max_le (by linarith) h
theorem overlap (d : ℝ) : (1-d)^3*(1+d)=1-2*d+2*d^3-d^4 := by ring
theorem loss (e x y : ℝ) (h : e≠0) : (e*x)/(e*y)=x/y := mul_div_mul_left x y h
theorem flux (a b x y : ℝ) (h : x^2+y^2=1) :
    (a+b*x)^2+(b*y)^2=a^2+b^2+2*a*b*x := by
  linear_combination b^2*h
theorem inverse (D h d e : ℝ) (p : D≠0) :
    D*(-h^3/D^4+2*h*d/D^3-e/D^2)+h*(h^2/D^3-d/D^2)+d*(-h/D^2)+e/D=0 := by
  field_simp
  ring
theorem relay (a b x y : ℝ) (h : a*b≠0)
    (p : a^2+b^2+2*a*b*x=a^2+b^2+2*a*b*y) : x=y := by
  apply mul_left_cancel₀ h
  linarith
#print axioms square
#print axioms split
#print axioms minimal
#print axioms optimal
#print axioms projectedDrive
#print axioms cost
#print axioms pure
#print axioms polar
#print axioms localize
#print axioms helstrom
#print axioms blockRoot
#print axioms hidden
#print axioms blind
#print axioms normCut
#print axioms budget
#print axioms edgeRank
#print axioms compact
#print axioms slope
#print axioms overlap
#print axioms loss
#print axioms flux
#print axioms inverse
#print axioms relay
theorem phaseZero (x : ℝ) (h : x = -x) : x = 0 := by linarith
theorem invisible (a b m : ℝ) (h : m = a*b) (k : a=0) : m=0 := by rw [h,k,zero_mul]
theorem voidBound (x y u v d : ℝ) (p : v≤u) (q : 1≤d) :
    (x+y)*v+(1+x)*(u-v) ≤ x*u+y*v+d*(u-v) := by
  nlinarith
theorem mixture (e x y : ℝ) :
    e*x^2+(1-e)*y^2-(e*x+(1-e)*y)^2=e*(1-e)*(x-y)^2 := by ring
theorem areaProduct (x y : ℝ) (n : ℕ) : (x*y)^n=x^n*y^n := mul_pow x y n
theorem noSwitch (a b : ℝ) (ha : 0<a) (hb : 0<b) (h : a*b=0) : False :=
  (mul_pos ha hb).ne' h
theorem weight (p q x y : ℝ) (a : 0<p) (b : 0<q) (u : y<x) :
    y < (p*x+q*y)/(p+q) ∧ (p*x+q*y)/(p+q)<x := by
  rw [lt_div_iff₀ (by positivity),div_lt_iff₀ (by positivity)]
  constructor <;> nlinarith
#print axioms phaseZero
#print axioms invisible
#print axioms voidBound
#print axioms mixture
#print axioms areaProduct
#print axioms noSwitch
#print axioms weight
-- h'=−a h + q m z, z'=−b z, (a+b)m=q. Verify the two-exponential solution.
theorem transfer (a b q m w x y : ℝ)
    (c : (a-b)*w=q*m) :
    -(1-w)*a*x-w*b*y = -a*((1-w)*x+w*y)+q*m*y := by
  linear_combination y*c
theorem weightIdentity (a b m q w : ℝ) (h : (a+b)*m=q)
    (p : (a-b)*w=q*m) : (a^2-b^2)*w=q^2 := by
  linear_combination q*h + (a+b)*p
theorem zeroOverlap (a b w : ℝ) (h : a>b) (p : (a-b)*w=0) : w=0 :=
  (mul_eq_zero.mp p).resolve_left (sub_ne_zero.mpr (ne_of_gt h))
theorem forget (p q : ℝ) (u : 0≤p) (v : 0≤q) : 1-(1-p)*(1-q) ≤ p+q := by
  nlinarith
#print axioms transfer
#print axioms weightIdentity
#print axioms zeroOverlap
#print axioms forget
end Readout
