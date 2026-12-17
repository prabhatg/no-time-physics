import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Early

-- LAW-0039. Every pairing can occur at the same fixed preparation.
theorem independent {A B W : Type} (f : A → W) (g : B → W) (a₀ : A) (b₀ : B) :
    (∀ a b, f a = g b) ↔ (∀ a, f a = f a₀) ∧ (∀ b, g b = f a₀) := by
  constructor
  · intro h
    exact ⟨fun a => (h a b₀).trans (h a₀ b₀).symm, fun b => (h a₀ b).symm⟩
  · rintro ⟨h,k⟩ a b
    exact (h a).trans (k b).symm

-- LAW-0052/57. The gap record here contains ALL differences.
theorem gapFiber {I : Type} (r s : I → ℝ) (anchor : I) :
    (∀ i j, s i - s j = r i - r j) ↔ ∃ t, ∀ i, s i = r i + t := by
  constructor
  · intro h
    exact ⟨s anchor - r anchor, fun i => by linarith [h i anchor]⟩
  · rintro ⟨t,h⟩ i j
    rw [h i,h j]
    ring

-- LAW-0055. An order-dependent local history, tested for every starting state.
inductive Op where | shift | mark
open Op
def phase (s : ℤ) : List Op → ℤ
  | [] => 0
  | shift :: t => phase (s+1) t
  | mark :: t => s + phase s t

theorem orderSplit (s offset : ℤ) (tail : List Op) :
    (phase s (shift :: mark :: tail) + offset) % 3 ≠
    (phase s (mark :: shift :: tail) + offset) % 3 := by
  simp only [phase]
  omega

-- LAW-0059. Populations with homogeneous independent retention, in expectation.
theorem overlap (n p q m u v : ℝ) (ha : n*p=m*u) (hb : n*q=m*v)
    (hc : n*p*q=m*u*v) (seen : n*p*q ≠ 0) : n=m := by
  apply mul_right_cancel₀ seen
  calc
    n*(n*p*q) = n*p*(n*q) := by ring
    _ = m*u*(m*v) := by rw [ha,hb]
    _ = m*(n*p*q) := by rw [hc]; ring

-- LAW-0061/64. A bypass preserves all admitted records, including controls.
theorem bypass {State Record : Type} (view : State → Record) (score : Record → ℝ)
    (x y : State) (same : view x=view y) (a b e : ℝ)
    (sep : (1+e)*a < (1-e)*b) :
    ¬(score (view x) ≤ (1+e)*a ∧ (1-e)*b ≤ score (view y)) := by
  rw [same]
  exact fun k => (not_le.mpr sep) (k.2.trans k.1)

-- LAW-0068. Lapse fixes u and bending fixes u+v in the one-template reduction.
theorem bending (u v : ℝ) (h : u ≠ 0) :
    ((u+v=2*u) ↔ v=u) ∧ u+(-u) ≠ 2*u ∧ u+0 ≠ 2*u := by
  constructor
  · constructor <;> intro h1 <;> linarith
  · constructor <;> intro h1 <;> apply h <;> linarith

-- LAW-0074. X is squared frequency after a nondegenerate affine change of variable.
open Polynomial
theorem stencil (a b c d : ℝ[X])
    (det : a*d-b*c=1) (cross : X*a*b+c*d=0) (kin : X*b^2+d^2=1) :
    b=0 ∧ c=0 ∧ a=d ∧ (a=1 ∨ a= -1) := by
  have b0 : b=0 := by
    by_contra nz
    have hb := natDegree_X_mul (pow_ne_zero 2 nz)
    rw [natDegree_pow] at hb
    have hd := natDegree_pow d 2
    rcases lt_trichotomy (X*b^2).natDegree (d^2).natDegree with h | h | h
    · have he := natDegree_add_eq_right_of_natDegree_lt h
      rw [kin,natDegree_one] at he
      omega
    · omega
    · have he := natDegree_add_eq_left_of_natDegree_lt h
      rw [kin,natDegree_one] at he
      omega
  have c0 : c=0 := by
    rw [b0] at kin cross
    linear_combination d * cross - c * kin
  have ad : a=d := by
    rw [b0] at kin det
    linear_combination d * det - a * kin
  refine ⟨b0,c0,ad,?_⟩
  apply eq_or_eq_neg_of_sq_eq_sq
  rw [ad]
  simpa [b0] using kin

-- LAW-0087. A sign per reverse passage leaves the two-reverse loop invariant.
theorem returnSign (x y z : ℝ) (nz : x*y*z ≠ 0) :
    (-x)*(-y) = x*y ∧ (-x)*(-y)*(-z) ≠ x*y*z := by
  constructor
  · ring
  · intro h
    apply nz
    linarith

-- LAW-0096. Radicals for the interior/exterior lapses are supplied as u,v.
theorem shell (R m M μ u v : ℝ) (r : R ≠ 0)
    (inside : R*u^2=R-2*m) (outside : R*v^2=R-2*M) (jump : R*(u-v)=μ) :
    M = m + μ*u - μ^2/(2*R) := by
  have h : (m + μ*u - M)*(2*R) = μ^2 := by
    rw [← jump]
    linear_combination R * inside - R * outside
  have q := (eq_div_iff (mul_ne_zero (two_ne_zero : (2 : ℝ) ≠ 0) r)).mpr h
  linarith

-- LAW-0097. These are squared quantities in the same normalization.
theorem modeCharge (p b : ℝ) (hb : 0 ≤ b) :
    4*p ≤ 4*(p+b) ∧ (4*p = 4*(p+b) ↔ b=0) := by
  constructor
  · linarith
  · constructor <;> intro h <;> linarith

-- LAW-0067. Source and gain-weighted reference mean at one gate.
theorem sidecar (a g ρ : ℝ) (ha : 0 < a) (hg : 0 < g) (hρ : 0 < ρ) (small : 2*g ≤ 1) :
    (∀ b r : ℝ, ρ*a=r*b → ρ*g=r*g → a=b) ∧
    (∃ b r j : ℝ, 0 < r ∧ 0 < j ∧ j ≤ 1 ∧ a < b ∧ ρ*a=r*b ∧ ρ*g=r*j) := by
  constructor
  · intro b r h k
    have : ρ=r := mul_right_cancel₀ hg.ne' k
    rw [← this] at h
    exact mul_left_cancel₀ hρ.ne' h
  · exact ⟨2*a, ρ/2, 2*g, by linarith, by linarith, small, by linarith, by ring, by ring⟩

-- LAW-0102. In a tag-resolved basis the interference term contains both amplitudes.
theorem tag {I : Type} (p q w : I → ℝ) (disjoint : ∀ i, p i = 0 ∨ q i = 0)
    (L : List I) (phaseFactor : ℝ) :
    (L.map fun i => phaseFactor * w i * p i * q i).sum = 0 := by
  induction L with
  | nil => rfl
  | cons i l ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    rcases disjoint i with h|h <;> simp [h]

#print axioms sidecar
#print axioms tag
#print axioms independent
#print axioms gapFiber
#print axioms orderSplit
#print axioms overlap
#print axioms bypass
#print axioms bending
#print axioms stencil
#print axioms returnSign
#print axioms shell
#print axioms modeCharge
end Early
