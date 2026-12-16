import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real
namespace Shared

noncomputable def F (x : ℝ) := (cosh x+cos x)/2

theorem hs (x : ℝ) (hx : 0≤x) : x ≤ sinh x := by
  have h : MonotoneOn (fun y : ℝ => sinh y - y) (Set.Icc 0 x) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 x)
    · exact (continuous_sinh.sub continuous_id).continuousOn
    · intro y _
      exact ((hasDerivAt_sinh y).sub (hasDerivAt_id' y)).differentiableAt.differentiableWithinAt
    · intro y _
      rw [((hasDerivAt_sinh y).sub (hasDerivAt_id' y)).deriv]
      linarith [one_le_cosh y]
  simpa using h (Set.left_mem_Icc.mpr hx) (Set.right_mem_Icc.mpr hx) hx

theorem trig (x : ℝ) (hx : 0≤x) : |sin x| ≤ x := by
  have h : MonotoneOn (fun y : ℝ => y - sin y) (Set.Icc 0 x) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 x)
    · exact (continuous_id.sub continuous_sin).continuousOn
    · intro y _
      exact ((hasDerivAt_id' y).sub (hasDerivAt_sin y)).differentiableAt.differentiableWithinAt
    · intro y _
      rw [((hasDerivAt_id' y).sub (hasDerivAt_sin y)).deriv]
      linarith [cos_le_one y]
  have k : MonotoneOn (fun y : ℝ => y + sin y) (Set.Icc 0 x) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 x)
    · exact (continuous_id.add continuous_sin).continuousOn
    · intro y _
      exact ((hasDerivAt_id' y).add (hasDerivAt_sin y)).differentiableAt.differentiableWithinAt
    · intro y _
      rw [((hasDerivAt_id' y).add (hasDerivAt_sin y)).deriv]
      linarith [neg_one_le_cos y]
  have a := h (Set.left_mem_Icc.mpr hx) (Set.right_mem_Icc.mpr hx) hx
  have b := k (Set.left_mem_Icc.mpr hx) (Set.right_mem_Icc.mpr hx) hx
  simp only [sin_zero] at a b
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem combine (x y : ℝ) (hx : 0≤x) (hy : 0≤y) : F x * F y ≤ F (x+y) := by
  have a : sin x * sin y ≤ sinh x*sinh y := by
    apply (le_abs_self _).trans
    rw [abs_mul]
    exact mul_le_mul ((trig x hx).trans (hs x hx)) ((trig y hy).trans (hs y hy))
      (abs_nonneg _) (hx.trans (hs x hx))
  have b : 0 ≤ (cosh x-cos x)*(cosh y-cos y) :=
    mul_nonneg (sub_nonneg.mpr ((cos_le_one x).trans (one_le_cosh x)))
      (sub_nonneg.mpr ((cos_le_one y).trans (one_le_cosh y)))
  unfold F
  rw [cosh_add,cos_add]
  linarith

theorem gapProduct (l : List ℝ) (h : ∀ x ∈ l, 0≤x) : (l.map F).prod ≤ F l.sum := by
  induction l with
  | nil => simp [F]
  | cons x l ih =>
    have hx := h x (by simp)
    have hl : ∀ y ∈ l, 0≤y := fun y hy => h y (by simp[hy])
    rw [List.map_cons,List.prod_cons,List.sum_cons]
    apply le_trans _ (combine x l.sum hx (List.sum_nonneg hl))
    apply mul_le_mul_of_nonneg_left (ih hl)
    unfold F
    linarith [one_le_cosh x, neg_one_le_cos x]

theorem singles (T : ℝ) :
    (∫ t in (0:ℝ)..T, 4*π/3*t^3) = π*T^4/3 := by
  rw [intervalIntegral.integral_const_mul,integral_pow];norm_num;ring

theorem pairScale (c ρ : ℝ) (h : 0<ρ) :
    ρ*(c/ρ)^2=c^2/ρ := by field_simp;ring

#print axioms hs
#print axioms trig
#print axioms combine
#print axioms gapProduct
#print axioms singles
#print axioms pairScale
end Shared
