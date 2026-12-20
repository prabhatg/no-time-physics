import Mathlib
open Finset
noncomputable section
namespace T358
variable {ι : Type} [Fintype ι]

def kernel (m s : ℝ) := m/(m-s)
def coord (m : ℝ) := (m-4)/(m+4)
theorem moments (m : ℝ) (h : 16 ≤ m) :
    2 * kernel m (-4) - 1 = coord m ∧ 2 * kernel m 4 - 1 = 1 / coord m := by
  unfold kernel coord
  have a : m-4 ≠ 0 := by linarith
  have b : m+4 ≠ 0 := by linarith
  rw [sub_neg_eq_add]
  constructor <;> field_simp <;> ring
theorem band (m : ℝ) (h : 16 ≤ m) (k : m ≤ 64) :
    3/5 ≤ coord m ∧ coord m ≤ 15/17 := by
  unfold coord
  have p : 0 < m+4 := by linarith
  constructor
  · rw [le_div_iff₀ p]; linarith
  · rw [div_le_iff₀ p]; linarith
theorem shifted (m : ℝ) (p : 4 < m) :
    kernel m 4 - kernel m 0 = 4/(m-4) := by
  unfold kernel
  have a : m-4 ≠ 0 := by linarith
  have b : m ≠ 0 := by linarith
  rw [sub_zero];field_simp;ring

def gram (y u v : ι → ℝ) := ∑ i, y i*u i*v i
def invQ (y u : ι → ℝ) := ∑ i, u i ^ 2 / y i
def dot (u v : ι → ℝ) := ∑ i, u i*v i
theorem split (y u v : ℝ) (h : y ≠ 0) :
    u^2 / y - 2*(u*v) + y*v*v = (u-y*v)^2/y := by field_simp;ring
theorem hankel (y u v : ι → ℝ) (h : ∀ i, 0 < y i) :
    0 ≤ invQ y u - 2*dot u v + gram y v v := by
  unfold invQ dot gram
  rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_nonneg
  intro i _
  rw [split _ _ _ (h i).ne']
  exact div_nonneg (sq_nonneg _) (h i).le
theorem schur (y u v : ι → ℝ) (h : ∀ i, 0 < y i)
    (sol : gram y v v = dot u v) : dot u v ≤ invQ y u := by
  linarith [hankel y u v h]
theorem localAtom (a b y t : ℝ) (hy : 0 < y) (ha : a ≤ y) (hb : y ≤ b) :
    0 ≤ (a+b)*(t*t) - y*t*t - a*b*(t^2/y) := by
  have e : (a+b)*(t*t) - y*t*t - a*b*(t^2/y) = (y-a)*(b-y)*t^2/y := by
    field_simp;ring
  rw [e]
  exact div_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.mpr ha)
    (sub_nonneg.mpr hb)) (sq_nonneg _)) hy.le
theorem localize (a b : ℝ) (y u : ι → ℝ) (h : ∀ i, 0 < y i)
    (ha : ∀ i, a ≤ y i) (hb : ∀ i, y i ≤ b) :
    a*b*invQ y u ≤ (a+b)*dot u u - gram y u u := by
  unfold invQ dot gram
  rw [mul_sum,mul_sum,← sum_sub_distrib]
  exact sum_le_sum fun i _ => sub_nonneg.mp (localAtom a b _ _ (h i) (ha i) (hb i))
theorem saturate (a b y : ℝ) (h : y ≠ 0) (k : y=a ∨ y=b) :
    (a+b)-y=a*b/y := by
  apply (eq_div_iff h).mpr
  rcases k with rfl|rfl <;> ring
theorem interval (A B H R a b : ℝ) (p : 0 < a*b)
    (lo : 0 ≤ H-2*R+R) (hi : a*b*H ≤ (a+b)*B-A) :
    (B+R)/2 ≤ (B+H)/2 ∧ (B+H)/2 ≤ (B+((a+b)*B-A)/(a*b))/2 := by
  have e := (le_div_iff₀ p).mpr hi
  constructor <;> linarith
theorem probe (u v : ℝ) : ((u+v)^2-u^2-v^2)/2=u*v := by ring
theorem spread (x y r : ℝ) : (x-r*y)^2=x^2-2*r*(x*y)+r^2*y^2 := by ring
theorem contraction (a b c : ℝ) (h : ∀ x y : ℝ, 0 ≤ a*x^2+2*c*x*y+b*y^2)
    (p : 0 < a) : c^2 ≤ a*b := by
  have t := h (-c) a
  have j : 0 ≤ a*(a*b-c^2) := by linarith
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right j p)
theorem projection (x y a b c : ℝ)
    (h : (x-y)^2 ≤ a*(b-2*c+c^2)) :
    x^2-2*x*y+y^2 ≤ a*b-2*a*c+a*c^2 := by linarith
theorem reflect (x y a b : ℝ) (h : x^2+y^2=1) :
    (x*a+y*b)^2+(y*a-x*b)^2=a^2+b^2 := by
  linear_combination (a^2+b^2)*h
theorem rankOne (x y a b : ℝ) :
    (x*a+y*b)^2+(x*b-y*a)^2=(x^2+y^2)*(a^2+b^2) := by ring
theorem tangent (a b c t : ℝ) :
    (a*t+b)^2-c=(a^2)*t^2+2*a*b*t+b^2-c := by ring
theorem isolate (a l t u : ℝ) (p : 0 < a) (h : l ≤ u)
    (k : a*(t-l)*(t-u) ≤ 0) : l ≤ t ∧ t ≤ u := by
  constructor
  · by_contra! e
    exact (not_lt_of_ge k) (mul_pos_of_neg_of_neg (mul_neg_of_pos_of_neg p
      (sub_neg.mpr e)) (sub_neg.mpr (lt_of_lt_of_le e h)))
  · by_contra! e
    exact (not_lt_of_ge k) (mul_pos (mul_pos p
      (sub_pos.mpr (lt_of_le_of_lt h e))) (sub_pos.mpr e))
theorem ratio (x y t c d r s u v : ℝ) (h : y=t*x) (w : x ≠ 0)
    (k : (y-c-t*(x-d))^2 ≤ r*(s-2*t*u+t^2*v)) :
    (d^2-r*v)*t^2+2*(r*u-c*d)*t+c^2-r*s ≤ 0 ∧ y/x=t := by
  constructor
  · linarith
  · exact (div_eq_iff w).mpr h
theorem odds (x y p q z : ℝ) (hx : x ≠ 0) (hp : p ≠ 0) (hz : z ≠ 0) :
    (2*q*(z*y)^2)/(p*(z*x)^2)=2*q/p*(y/x)^2 := by field_simp;ring
theorem fraction (x y : ℝ) (h : 0 ≤ x) (k : x ≤ y) :
    x/(1+x) ≤ y/(1+y) := by
  rw [div_le_div_iff₀ (by linarith : 0<1+x) (by linarith : 0<1+y)]
  linarith
theorem constantRemoved (m c t : ℝ) (h : 0 < m) (p : 0 < t) :
    ((c+kernel m 0)-(c+kernel m (-t)))/t=1/(m+t) := by
  unfold kernel
  rw [sub_zero, sub_neg_eq_add];field_simp;ring
theorem third (m : ℝ) (h : 4 < m) :
    (m+2)/(m-4)=((m+2)/(m+4))/(4*((m+2)/(m+4))-3) := by
  have a : m-4 ≠ 0 := by linarith
  have b : m+4 ≠ 0 := by linarith
  have c : 4*((m+2)/(m+4))-3=(m-4)/(m+4) := by field_simp;ring
  rw [c];field_simp
theorem contact (c s : ℝ) : c*s*(s+4) = c*(s^2+4*s) := by ring
theorem transferWeight (m : ℝ) :
    m^2/(m^2+2^2)=kernel (m^2) (-4) := by unfold kernel;ring_nf
theorem work (m v u : ℝ) (h : 0 < m) :
    (m*v*u)^2/(8*(m^2+4))=u^2/8*(kernel (m^2) (-4)*v^2) := by
  unfold kernel; rw [sub_neg_eq_add];field_simp
  <;>ring
theorem mass (x c : ℝ) : 4+x^2*c-x^2*c=4 := by ring
theorem grav (x u v : ℝ) (h : u+v=x) : u^2+2*u*v+v^2=x^2 := by rw [← h];ring
theorem ratioOrder (l t a : ℝ) (ha : a ≠ 0) :
    (a*t)^2/(a*l)^2=t^2/l^2 := by rw [mul_pow,mul_pow];exact mul_div_mul_left _ _ (pow_ne_zero _ ha)
theorem alias (x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y := by ring
end T358
#print axioms T358.moments
#print axioms T358.band
#print axioms T358.shifted
#print axioms T358.split
#print axioms T358.hankel
#print axioms T358.schur
#print axioms T358.localAtom
#print axioms T358.localize
#print axioms T358.saturate
#print axioms T358.interval
#print axioms T358.probe
#print axioms T358.spread
#print axioms T358.contraction
#print axioms T358.projection
#print axioms T358.reflect
#print axioms T358.rankOne
#print axioms T358.tangent
#print axioms T358.isolate
#print axioms T358.ratio
#print axioms T358.odds
#print axioms T358.fraction
#print axioms T358.constantRemoved
#print axioms T358.third
#print axioms T358.contact
#print axioms T358.transferWeight
#print axioms T358.work
#print axioms T358.mass
#print axioms T358.grav
#print axioms T358.ratioOrder
#print axioms T358.alias
