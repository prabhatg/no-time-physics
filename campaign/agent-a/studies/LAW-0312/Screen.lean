import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Screen
open Finset
variable {K : Type} [Field K] {n : ℕ}
open Classical in
noncomputable def leib [Fintype (Equiv.Perm (Fin n))]
    (sign : Equiv.Perm (Fin n) → K) (M : Fin n → Fin n → K) :=
  ∑ σ, sign σ * ∏ i, M i (σ i)

theorem descend (σ : Equiv.Perm (Fin n)) (h : ∀ i, σ i ≤ i) : σ = Equiv.refl _ := by
  apply Equiv.ext
  intro i
  change σ i = i
  by_contra e
  have z : (∑ j, (σ j).val) < ∑ j : Fin n, j.val :=
    sum_lt_sum (fun j _ => show (σ j).val ≤ j.val from h j)
      ⟨i,mem_univ i,show (σ i).val < i.val from lt_of_le_of_ne (h i) (fun he => e (Fin.ext he))⟩
  exact z.ne (Equiv.sum_comp σ (fun j => j.val))

section
variable [Fintype (Equiv.Perm (Fin n))]
variable (sign : Equiv.Perm (Fin n) → K) (hs : sign (Equiv.refl _) = 1)
include hs
theorem triangular (M : Fin n → Fin n → K) (d : K)
    (tri : ∀ i j, i < j → M i j = 0) (diag : ∀ i, M i i = d) :
    leib sign M = d^n := by
  classical
  unfold leib
  rw [sum_eq_single (Equiv.refl (Fin n))]
  · simp [hs,diag]
  · intro σ _ h
    have b : ¬ ∀ i, σ i ≤ i := fun a => h (descend σ a)
    obtain ⟨i,hi⟩ := not_forall.mp b
    rw [prod_eq_zero (mem_univ i) (tri i (σ i) (lt_of_not_ge hi)),mul_zero]
  · simp
theorem strict (M : Fin n → Fin n → K) (hn : n ≠ 0)
    (tri : ∀ i j, i ≤ j → M i j = 0) : leib sign M = 0 := by
  rw [triangular sign hs M 0 (fun i j h => tri i j h.le) (fun i => tri i i le_rfl),zero_pow hn]
theorem retarded (M : Fin n → Fin n → K) (tri : ∀ i j, i ≤ j → M i j = 0) :
    leib sign (fun i j => (if i = j then 1 else 0) + M i j) = 1 := by
  apply (triangular sign hs _ 1 _ _).trans (one_pow n)
  · intro i j hij
    simp [ne_of_lt hij, tri i j hij.le]
  · intro i
    simp [tri i i le_rfl]
end

variable {G ι : Type} [Group G]
def adj (g x : G) := g * x * g⁻¹
theorem center (g z x : G) (hz : ∀ y, z*y = y*z) : adj (z*g) x = adj g x := by
  calc
    _ = z * adj g x * z⁻¹ := by simp [adj,mul_assoc]
    _ = _ := by rw [hz]; simp [mul_assoc]
omit [Field K] in
theorem blind (F : (ι → G → G) → K) (U z : ι → G) (h : ∀ i y, z i*y = y*z i) :
    F (fun i => adj (z i*U i)) = F (fun i => adj (U i)) := by
  exact congrArg F (funext fun i => funext fun x => center _ _ x (h i))

theorem cancel {Ω : Type} (I : (Ω → K) → K) (s : Ω → Ω) (w W : Ω → K)
    (z : K) (hn : z ≠ 1) (inv : ∀ f, I (fun i => f (s i)) = I f)
    (hom : ∀ f, I (fun i => z*f i) = z*I f)
    (hw : ∀ i, w (s i) = w i) (hW : ∀ i, W (s i) = z*W i) :
    I (fun i => w i * W i) = 0 := by
  let f := fun i => w i * W i
  have a : (fun i => f (s i)) = fun i => z*f i := by
    funext i
    simp only [f,hw,hW]; ring
  have b := inv f
  rw [a,hom] at b
  exact (mul_eq_zero.mp (show (z-1)*I f = 0 by rw [sub_mul,b,one_mul,sub_self])).resolve_left (sub_ne_zero.mpr hn)

theorem finiteCancel {Ω : Type} [Fintype Ω] (s : Equiv.Perm Ω) (w W : Ω → K)
    (z : K) (hn : z ≠ 1) (hw : ∀ i, w (s i) = w i) (hW : ∀ i, W (s i) = z*W i) :
    (∑ i, w i * W i) = 0 :=
  cancel (fun f => ∑ i, f i) s w W z hn (fun f => Equiv.sum_comp s f)
    (fun _ => (mul_sum _ _ _).symm) hw hW

theorem fourthUpper (x : ℝ) (h : 1 ≤ 6*x) (u : x ≤ 1) :
    1 ≤ 259*x^3-258*x^4 := by
  have hx : 0 ≤ x := by linarith
  nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr u) (sub_nonneg.mpr h))
    (show 0 ≤ 43*x^2+7*x+1 by positivity)]
theorem thirdUpper (x y : ℝ) (h : 1 ≤ 6*x) (u : x ≤ 1) (r : y^2 ≤ x^3) :
    1 ≤ 43*x^2-42*y^2 := by
  have hx : 0 ≤ x := by linarith
  nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr u) (sub_nonneg.mpr h))
    (show 0 ≤ 7*x+1 by positivity)]
theorem thirdLower (x y : ℝ) (h : 3*x ≤ 2) (r : y^2 ≤ x^3) :
    3*y^2-2*x^2 ≤ 0 := by
  nlinarith [mul_nonneg (sq_nonneg x) (sub_nonneg.mpr h)]
theorem threshold (a b c : ℝ) (h : 1 ≤ a) (tri : a ≤ b+c) :
    1 ≤ 2*b ∨ 1 ≤ 2*c := by
  by_contra! k
  linarith
theorem phaseFrustration (a b c : ℝ) (ab : a*b < 0) (bc : b*c < 0) :
    0 < a*c := by
  by_contra! h
  nlinarith [mul_nonpos_of_nonpos_of_nonneg h (sq_nonneg b),mul_pos_of_neg_of_neg ab bc]
theorem compensation (d x : ℝ) (hd : 0 < d) (hx : x < 1) :
    2*(1-d*(1-x)) < 2-d*(1-x^2) := by
  nlinarith [mul_pos hd (sq_pos_of_pos (sub_pos.mpr hx))]
theorem overlap (x y : ℝ) (hx : 0 ≤ x) (h : x < y) (hy : y ≤ 1) :
    (1-y)^3*(1+y) < (1-x)^3*(1+x) := by
  have a : (1-y)^2 < (1-x)^2 := by nlinarith
  have b : 1-y^2 ≤ 1-x^2 := by nlinarith
  have c := mul_lt_mul_of_le_of_lt_of_nonneg_of_pos b a (sq_nonneg _) (show 0 < 1-x^2 by nlinarith)
  nlinarith
end Screen
#print axioms Screen.descend
#print axioms Screen.triangular
#print axioms Screen.strict
#print axioms Screen.retarded
#print axioms Screen.center
#print axioms Screen.blind
#print axioms Screen.cancel
#print axioms Screen.finiteCancel
#print axioms Screen.fourthUpper
#print axioms Screen.thirdUpper
#print axioms Screen.thirdLower
#print axioms Screen.threshold
#print axioms Screen.phaseFrustration
#print axioms Screen.compensation
#print axioms Screen.overlap
