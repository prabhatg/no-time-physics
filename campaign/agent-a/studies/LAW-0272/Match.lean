import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Paired
-- phase, twice the fundamental index for a colour instanton
def signedColour (d u v q w : ℤ) := d+u+v+2*(q+w)
def em3 (d u v q w l : ℤ) := 2*d+8*(u+v)+10*(q+w)+6*l
theorem anomaly :
    signedColour 1 1 (-1) 1 (-1) = 1 ∧
    (-2 * signedColour 1 1 (-1) 1 (-1)) % 2 = 0 ∧
    em3 1 1 (-1) 1 (-1) 1 = 8 ∧
    signedColour 1 1 1 1 (-1) = 3 ∧ em3 1 1 1 1 (-1) 1 = 24 := by decide

-- In order: Phi LLc, Phi* NN, NLH, NLcH*, both chi-N transitions,
-- lepton decays, forbidden bare masses, N-lepton mixing, single L and Lc mixings
def terms (p l c n h a b x e mu tau : ℤ) : List ℤ :=
 [p+l+c,-p+n+n,n+l+h,n+c-h,-a+x-p-h,-b+x-p+h,
  a+e-mu,-b+tau-mu,l+c,n+n,n+e+h,l-e,c+e]
theorem allowed : terms 2 (-1) (-1) 1 0 0 0 2 0 0 0 =
  [0,0,0,0,0,0,0,0,-2,2,1,-1,-1] := by decide
theorem shifted : terms 2 (-1) (-1) 1 0 6 6 8 (-6) 0 6 =
  [0,0,0,0,0,0,0,0,-2,2,-5,5,-7] := by decide
theorem triplets (w : ℤ) : 2*w + 0 + (-2*w) = 0 ∧
    (-2*w) % 2 = 0 := by constructor <;> omega
theorem portal (p x : ℤ) : -p+p-x+x=0 := by ring
theorem common (p l c n h : ℤ) (a : p+l+c=0) (b : -p+n+n=0)
    (d : n+l+h=0) : n+c-h=0 := by omega
theorem parity (i j k : ℤ) (h : 2*i+1 + 2*j = 2*k) : False := by omega

-- t=y²|H|², z=|phi|². A is the light diagonal at t=0.
-- c=0 choice B=I cannot have the target polynomial evaluated at A+t.
theorem wrongBranch (z t P : ℝ) (hz : 0<z) (ht : 0<t) (hp : 0<P) :
    -t*(P*z*t) ≠ 0 := by
  have h : 0 < t*(P*z*t) := by positivity
  linarith
-- c=1, B=diag(1,0). x and y are squared mixing strengths.
def detK (A C z t x y l : ℝ) :=
  (A+t-l)*(A-l)*(C+t-l)-z*t*((A-l)*x+(A+t-l)*y)
theorem forced (A C z t x y P : ℝ) (hz : 0<z) (ht : 0<t)
    (eq : ∀ l, detK A C z t x y l = detK A C z t P 0 l) :
    y=0 ∧ x=P := by
  have u := eq A
  have v := eq (A+t)
  unfold detK at u v
  have h : z*t*t ≠ 0 := by positivity
  constructor
  · apply (mul_eq_zero.mp (show z*t*t*y=0 by linear_combination -u)).resolve_left h
  · apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show z*t*t*(x-P)=0 by linear_combination v)).resolve_left h

-- polarized optical numerator, two independent sources a+ib and c+id
def spin (s m n a b c d : ℝ) :=
   (s-(m+n)^2)*a*c+(s-(m-n)^2)*b*d
def bos (m n a b c d : ℝ) :=
   (m*a+n*a)*(m*c+n*c)+(m*b-n*b)*(m*d-n*d)
theorem response (s m n a b c d : ℝ) :
    spin s m n a b c d + bos m n a b c d = s*(a*c+b*d) := by
  unfold spin bos
  ring
theorem positive (s m n a b : ℝ) (hs : 0<s) (h : 0<a^2+b^2) :
    0 < spin s m n a b a b + bos m n a b a b := by
  rw [response,←sq,←sq]
  exact mul_pos hs h
theorem oddEven (s m n a b : ℝ) :
    spin s m n a 0 0 b + bos m n a 0 0 b = 0 := by rw [response]; ring
theorem difference (m n d k : ℝ) :
  (m*(k-d)+n*d)^2-(m*(k-d)-n*d)^2 = 4*m*n*d*(k-d) := by ring
theorem offDiagonal (m n x y : ℝ) :
  (m*x+n*x)^2 - (m*x-n*x)^2 = 4*m*n*x^2 ∧
  (m*y-n*y)^2 - (m*y+n*y)^2 = -4*m*n*y^2 := by constructor <;> ring
-- response rotation at fixed eigenvalues, quadrature derivative
theorem twist (x y v : ℝ) (h : x ≠ y) (hv : v ≠ 0) :
    0 < ((x-y)*v)^2 := sq_pos_of_ne_zero (mul_ne_zero (sub_ne_zero.mpr h) hv)
-- Count experiments with fixed cycle number C and defect count D.
theorem scale (a T f H : ℝ) (ha : 0<a) :
    (T*a)*(f/a)=T*f ∧ (H/a)*a=H := by
  constructor <;> field_simp
  ring
end Paired
#print axioms Paired.anomaly
#print axioms Paired.allowed
#print axioms Paired.shifted
#print axioms Paired.triplets
#print axioms Paired.portal
#print axioms Paired.common
#print axioms Paired.parity
#print axioms Paired.wrongBranch
#print axioms Paired.forced
#print axioms Paired.response
#print axioms Paired.positive
#print axioms Paired.oddEven
#print axioms Paired.difference
#print axioms Paired.offDiagonal
#print axioms Paired.twist
#print axioms Paired.scale
namespace Paired
-- Chord triangle k12≤k1+k2 and two free unit masses give the pair threshold.
theorem triangle (a b c x y : ℝ) (ha : 0≤a) (hb : 0≤b)
    (hc : 0≤c) (ht : c≤a+b) (hx : 0≤x) (hy : 0≤y)
    (mx : x^2=1+a^2) (my : y^2=1+b^2) : 4+c^2 ≤ (x+y)^2 := by
  have u : (1+a*b)^2 ≤ (x*y)^2 := by
    rw [mul_pow, mx, my]
    nlinarith [sq_nonneg (a-b)]
  have v : 1+a*b ≤ x*y := by
    by_contra! no
    nlinarith [mul_nonneg hx hy]
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (show 0≤a+b+c by positivity)]
theorem blocked (p q b k h : ℝ) (hp : 0<p) (hq : q≤k)
    (shift : q^2-b^2≤2*p*h) (cut : p^2+2*p*(k+h)<4)
    (pair : 4+b^2≤(p+q)^2) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hq hp.le]
end Paired
#print axioms Paired.triangle
#print axioms Paired.blocked
