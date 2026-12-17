import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Real
namespace Modes
noncomputable def d (x : ℝ) := 1+x+x^2/3
noncomputable def e (x : ℝ) := 1-x+x^2/3

theorem pos (x : ℝ) : 0<d x ∧ 0<e x := by
  unfold d e
  constructor <;> nlinarith [sq_nonneg (2*x-3),sq_nonneg (2*x+3)]

theorem dd (x : ℝ) : HasDerivAt d (1+2*x/3) x := by
  have a := hasDerivAt_id' x
  unfold d
  convert (a.const_add 1).add ((a.pow 2).div_const 3) using 1
  ring
theorem de (x : ℝ) : HasDerivAt e (-1+2*x/3) x := by
  have a := hasDerivAt_id' x
  unfold e
  convert (a.const_sub 1).add ((a.pow 2).div_const 3) using 1
  ring

theorem inc (f g : ℝ → ℝ) (y : ℝ) (hy : 0 ≤ y)
    (h : ∀ x, HasDerivAt f (g x) x)
    (hpos : ∀ x, 0 ≤ x → x ≤ y → 0 ≤ g x) : f 0 ≤ f y := by
  have m : MonotoneOn f (Set.Icc 0 y) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 y)
    · exact fun x _ => (h x).continuousAt.continuousWithinAt
    · exact fun x _ => (h x).differentiableAt.differentiableWithinAt
    · intro x hx
      have b := interior_subset hx
      rw [(h x).deriv]
      exact hpos x b.1 b.2
  exact m (Set.left_mem_Icc.mpr hy) (Set.right_mem_Icc.mpr hy) hy

theorem lowerD (y : ℝ) (hy : 0≤y) : log (d y) ≤ y := by
  have l := inc _ _ y hy (fun x => (hasDerivAt_id' x).sub
    ((dd x).log (pos x).1.ne')) (by
      intro x hx _
      apply sub_nonneg.mpr
      rw [div_le_iff₀ (pos x).1]
      unfold d
      nlinarith)
  simp [show d 0=1 by norm_num [d]] at l
  linarith

theorem lowerR (y : ℝ) (hy : 0≤y) :
    -2*y ≤ log (e y)-log (d y) := by
  have l := inc _ _ y hy (fun x =>
    (((de x).log (pos x).2.ne').sub ((dd x).log (pos x).1.ne')).add
      ((hasDerivAt_id' x).const_mul 2)) (by
        intro x hx _
        have p := (pos x).1
        have q := (pos x).2
        field_simp
        apply div_nonneg _ (by positivity)
        unfold d e
        nlinarith [sq_nonneg (x^2)])
  simp [show d 0=1 by norm_num [d],show e 0=1 by norm_num [e]] at l
  linarith

theorem upperD (y : ℝ) (hy : 0≤y) (hs : y^2≤3) :
    y/2 ≤ log (d y) := by
  have l := inc _ _ y hy (fun x => ((dd x).log (pos x).1.ne').sub
    ((hasDerivAt_id' x).div_const 2)) (by
      intro x hx hxy
      have p := (pos x).1
      field_simp
      apply div_nonneg _ (by positivity)
      unfold d
      nlinarith)
  simp [show d 0=1 by norm_num [d]] at l
  linarith

theorem upperR (y : ℝ) (hy : 0≤y) (hs : y^2≤3) :
    log (e y)-log (d y) ≤ -y := by
  have l := inc _ _ y hy (fun x =>
    (((dd x).log (pos x).1.ne').sub ((de x).log (pos x).2.ne')).sub
      (((hasDerivAt_id' x).const_mul 2).div ((dd x).sub (hasDerivAt_id' x))
      (show d x-x ≠ 0 by unfold d; nlinarith [sq_nonneg x]))) (by
        intro x hx hxy
        have p := (pos x).1
        have q := (pos x).2
        have a : 0 < d x-x := by unfold d; nlinarith [sq_nonneg x]
        field_simp
        apply div_nonneg _ (by positivity)
        unfold d e
        have m : 0 ≤ x^2 * (3-x^2) := mul_nonneg (sq_nonneg _) (by nlinarith)
        nlinarith)
  simp [show d 0=1 by norm_num [d],show e 0=1 by norm_num [e]] at l
  have a : 0 < d y-y := by unfold d; nlinarith [sq_nonneg y]
  have u : y ≤ 2*y/(d y-y) := by
    rw [le_div_iff₀ a]
    unfold d
    nlinarith [mul_le_mul_of_nonneg_left hs hy]
  linarith

theorem reflect (y : ℝ) (hy : 0<y) :
    d (3/y)=3*d y/y^2 ∧ e (3/y)=3*e y/y^2 := by
  unfold d e
  constructor <;> field_simp <;> ring

theorem contract (x : ℝ) (hi : x ≤ 4) (lo : 1 ≤ x) : |1-2/5*x| ≤ 3/5 := by
  rw [abs_le]
  constructor <;> linarith

theorem iterate (r : ℕ → ℝ) (x : ℝ) (hi : x ≤ 4) (lo : 1 ≤ x)
    (h : ∀ n, r (n+1) = (1-2/5*x)*r n) (n : ℕ) :
    |r n| ≤ (3/5)^n * |r 0| := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [h, abs_mul, pow_succ', mul_assoc]
    exact mul_le_mul (contract x hi lo) ih (abs_nonneg _) (by norm_num)
#print axioms lowerD
#print axioms lowerR
#print axioms upperD
#print axioms upperR
#print axioms reflect
#print axioms iterate
end Modes
