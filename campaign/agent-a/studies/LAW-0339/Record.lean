import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
namespace Record
noncomputable section

theorem causaldet {n : ℕ} (A : Matrix (Fin n) (Fin n) ℚ)
    (h : ∀ i j, i < j → A i j = 0) (d : ∀ i, A i i=1) :
    A.det = 1 := by
  rw [Matrix.det_of_lowerTriangular A (fun {i j} h' => h i j h')]
  simp [d]

-- The finite Fredholm reduction, in any noncommutative ring.
theorem sandwich {R : Type*} [Ring R] (U W V T P Q g : R)
    (hp : U * V = P) (hq : T * W = Q) (hg : U*g=g*U) :
    U * (1+g*(V*T)) * W = U*W + g*(P*Q) := by
  rw [← hp, ← hq, mul_add, mul_one, add_mul, ← mul_assoc U g, hg]
  simp only [mul_assoc]

theorem reduced {K : Type*} [Field K] {n : ℕ}
    (U W V T P Q g : Matrix (Fin n) (Fin n) K)
    (hp : U * V = P) (hq : T * W = Q) (hg : U*g=g*U)
    (hu : U.det = 1) (hw : W.det = 1) :
    (U*W + g*(P*Q)).det = (1+g*(V*T)).det := by
  rw [← sandwich U W V T P Q g hp hq hg, Matrix.det_mul,
    Matrix.det_mul, hu, hw, one_mul, mul_one]

variable (x y v b t s r g a c h k : ℝ)
theorem translation : (x-h)^2+(x-k)^2=2*(x-(h+k)/2)^2+(h-k)^2/2 := by ring
theorem phase : x*(x-k)/2-x*(x-h)/2=x*(h-k)/2 := by ring
theorem gram : (x+y)^2*(x-y)^2=(x^2-y^2)^2 := by ring
theorem revision :
    (1+5*v/8)*1-(-1/16)*(v*b-t*t) = 1+5*v/8+(v*b-t^2)/16 := by ring
theorem variance_floor (hv : 0 ≤ v) (hc : t^2 ≤ v*b) :
    1 ≤ 1+5*v/8+(v*b-t^2)/16 := by linarith
theorem work (w : ℝ) (hw : w = 5*v/8) :
    (1+5*v/8+(v*v-v^2)/16 = 1+w) ∧ v/2 = 4*w/5 := by
  rw [hw];constructor <;> ring
theorem inclusive : (1+x)/2 + (1-x)/2 = 1 := by ring
theorem valid (u : -1 ≤ x) (w : x ≤ 1) : 0 ≤ (1-x)/2 ∧ (1-x)/2 ≤ 1 := by
  constructor <;> linarith
theorem determinant_bound (w : ℝ) (hw : 0 < w) :
    (1+w)^2/(4*w) = 1+(w+1/w-2)/4 := by
  field_simp; ring
theorem reciprocal_cost (u : 0 < x) : 0 ≤ x+1/x-2 := by
  field_simp
  exact div_nonneg (by nlinarith [sq_nonneg (x-1)]) u.le

def costs : List ℝ → ℝ
| [] => 0
| a::l => a+costs l

def excess : List ℝ → ℝ
| [] => 1
| a::l => (1+a/4)*excess l

theorem nonneg_costs (l : List ℝ) (p : ∀ z ∈ l, 0 ≤ z) : 0 ≤ costs l := by
  induction l with
  | nil => simp [costs]
  | cons a l ih =>
    exact add_nonneg (p a (by simp)) (ih (fun z hz => p z (by simp [hz])))

theorem product_floor (l : List ℝ) (p : ∀ z ∈ l, 0 ≤ z) :
    1 + costs l/4 ≤ excess l := by
  induction l with
  | nil => simp [excess,costs]
  | cons a l ih =>
    have ha := p a (by simp)
    have hp : ∀ z ∈ l, 0 ≤ z := fun z hz => p z (by simp [hz])
    have h := ih hp
    have h1 := nonneg_costs l hp
    rw [costs, excess]
    nlinarith [mul_nonneg ha h1, mul_nonneg ha (sub_nonneg.mpr h)]

theorem chsh (hs : 0<s) (hu : s<1) :
    2 < 2*(1-s^2+s) := by nlinarith [mul_pos hs (sub_pos.mpr hu)]
theorem battery (hs : 0<s) :
    2 < 2*(1-s^2+g*s) ↔ s<g := by
  constructor
  · intro h; by_contra! hn; nlinarith [mul_le_mul_of_nonneg_right hn hs.le]
  · intro h; nlinarith [mul_pos (sub_pos.mpr h) hs]
theorem layered (f : ℕ → ℝ) (a : ℝ) (ha : 0 ≤ a) (z : f 0=1)
    (step : ∀ n, a*f n ≤ f (n+1)) (n : ℕ) : a^n ≤ f n := by
  induction n with
  | zero => simp [z]
  | succ n ih =>
    rw [pow_succ']
    exact le_trans (mul_le_mul_of_nonneg_left ih ha) (step n)

theorem strip_cancel (d e j l : ℝ) :
    (d-e)*l+(j-l)*d=j*d-l*e := by ring
theorem locality_scaling (u : ℝ) (hu : 0<u) :
    (u^8*(1/u^6))^2*(1/u^6) = 1/u^2 := by field_simp; ring
theorem charge (a b c d : ℝ) :
    a*(b+c)-b*a-a*c+d=d := by ring
theorem ruler (r c : ℝ) : (r*4)*(c/2)^2=r*c^2 := by ring
theorem phase_rival (x y : ℝ) :
    (1+x)/2*y+(1-x)/2*(-y)=x*y := by ring

-- Four-path witness after dividing through by the isolated unit phase.
-- (x,y), (u,v), (w,t) are the three complex differences.
theorem phase_witness (x y u v w t : ℝ)
    (X : (1+x)^2+y^2=1) (Y : (1+u)^2+v^2=1) (Z : (1+w)^2+t^2=1) :
    x^2+y^2 ≤ 3*((x+u)^2+(y+v)^2)+8*((w+y)^2+(t-x)^2) := by
  have hx : x ≤ 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
  have hu : u ≤ 0 := by nlinarith [sq_nonneg u, sq_nonneg v]
  have h1 : x^2 ≤ (x+u)^2 := by nlinarith [mul_nonneg_of_nonpos_of_nonpos hx hu, sq_nonneg u]
  have h2 : y^2 ≤ 2*x^2+2*(x+y)^2 := by nlinarith [sq_nonneg (2*x+y)]
  have h3 : (x+y)^2 ≤ 4*((w+y)^2+(t-x)^2) := by
    have id : (w+y)*(2+w-y)+(t-x)*(t+x)=2*(x+y) := by nlinarith
    have h4 : (2+w-y)^2+(t+x)^2 ≤ 16 := by
      have ht : (1-y)^2+x^2 ≤ 9 := by
        have hxx : -2 ≤ x := by nlinarith [sq_nonneg y]
        have hyy : -1 ≤ y := by nlinarith [sq_nonneg (1+x)]
        nlinarith
      nlinarith [sq_nonneg ((1+w)*3-(1-y)),sq_nonneg (3*t-x)]
    have hh : 4*(x+y)^2 =
      ((w+y)^2+(t-x)^2)*((2+w-y)^2+(t+x)^2) -
      ((w+y)*(t+x)-(t-x)*(2+w-y))^2 := by
      rw [show 4*(x+y)^2=(2*(x+y))^2 by ring, ← id];ring
    nlinarith [sq_nonneg ((w+y)*(t+x)-(t-x)*(2+w-y)),
      mul_nonneg (add_nonneg (sq_nonneg (w+y)) (sq_nonneg (t-x)))
        (sub_nonneg.mpr h4)]
  nlinarith [sq_nonneg (y+v)]
-- Quantitative steps in the closed-walk argument.
theorem threshold (d i j k edits : ℕ)
    (a : 2*d ≤ i) (b : 2*d ≤ j) (c : 2*d ≤ k) (e : 3 ≤ edits) :
    6*d+3 ≤ i+j+k+edits := by omega
theorem equality_case (d i j k edits : ℕ)
    (a : 2*d ≤ i) (b : 2*d ≤ j) (c : 2*d ≤ k) (e : 3 ≤ edits)
    (h : i+j+k+edits=6*d+3) : i=2*d ∧ j=2*d ∧ k=2*d ∧ edits=3 := by omega
theorem rotations (d : ℕ) :
    Fintype.card (Fin 2 × Fin 2 × Fin (6*d+3)) = 12*(2*d+1) := by simp;ring
theorem junction_identity (x y z : ℝ) :
    (x+y+z)^3-(x+y)^3-(x+z)^3-(y+z)^3+x^3+y^3+z^3=6*x*y*z := by ring

-- If A and B have no common null vector, the SJ pencil has no null vector.
-- The positivity identity and the retarded kernel implication enter explicitly.
theorem pencil {V : Type*} [AddCommGroup V]
    (H B J K : V → V) (q : V → ℝ)
    (im : ∀ v, K v = 0 → q v = 0)
    (psd : ∀ v, q v = 0 → B v = 0)
    (skew : ∀ v, B v = 0 → J v = 0)
    (realpart : ∀ v, B v = 0 → K v = H v)
    (inj : ∀ v, H v + J v = 0 → v = 0)
    (v : V) (h : K v = 0) : v = 0 := by
  have b := psd v (im v h)
  apply inj
  rw [skew v b, add_zero, ← realpart v b, h]

theorem gram_positive (hr : 0 ≤ r) (hr' : r ≤ 1) (hu : 0 ≤ u) :
    0 ≤ r*(x^2+y^2)+(1-r)*u :=
  add_nonneg (mul_nonneg hr (add_nonneg (sq_nonneg x) (sq_nonneg y))) (mul_nonneg (sub_nonneg.mpr hr') hu)
theorem gaussian_pivot {K : Type*} [Field K] (a b d z : K) (ha : a ≠ 0)
    (h : z^2 * (a*(d-b^2/a)) = 1) : z^2 * (a*d-b^2)=1 := by
  rw [show a*d-b^2=a*(d-b^2/a) by field_simp; ring]
  exact h
#print axioms causaldet
#print axioms sandwich
#print axioms reduced
#print axioms translation
#print axioms phase
#print axioms gram
#print axioms revision
#print axioms variance_floor
#print axioms work
#print axioms inclusive
#print axioms valid
#print axioms determinant_bound
#print axioms reciprocal_cost
#print axioms nonneg_costs
#print axioms product_floor
#print axioms chsh
#print axioms battery
#print axioms layered
#print axioms strip_cancel
#print axioms locality_scaling
#print axioms charge
#print axioms ruler
#print axioms phase_rival
#print axioms phase_witness
#print axioms threshold
#print axioms equality_case
#print axioms rotations
#print axioms junction_identity
#print axioms pencil
#print axioms gram_positive
#print axioms gaussian_pivot
end
end Record
