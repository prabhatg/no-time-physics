import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Set
namespace Band
set_option maxHeartbeats 800000
noncomputable section

variable (a b : ℝ) (ha : 0<a) (hab : a<b)
def μ := volume.restrict (Ioc a b)

include ha hab in
theorem bandLog : (∫ r, 1/r ∂μ a b) = Real.log (b/a) := by
  rw [← integral_one_div_of_pos ha (ha.trans hab), intervalIntegral.integral_of_le hab.le]
  rfl

include ha in
theorem pos : ∀ᵐ r ∂μ a b, 0<r := by
  filter_upwards [ae_restrict_mem (μ := volume) (measurableSet_Ioc (a:=a) (b:=b))] with r hr
  exact ha.trans hr.1

variable (p : ℝ → ℝ)
def A := ∫ r, p r/r^4 ∂μ a b
def B := ∫ r, r^2/p r ∂μ a b

include ha hab in
theorem cubic (c : ℝ) (hc : 0<c) (hp : ∀ᵐ r ∂μ a b, p r=c*r^3) :
    A a b p = c*Real.log (b/a) ∧ B a b p = c⁻¹*Real.log (b/a) := by
  unfold A B
  rw [← bandLog a b ha hab, ← integral_const_mul, ← integral_const_mul]
  constructor
  · apply integral_congr_ae
    filter_upwards [hp,pos a b ha] with r h hr
    rw [h]
    field_simp
    ring
  apply integral_congr_ae
  filter_upwards [hp,pos a b ha] with r h hr
  rw [h]
  field_simp
  ring

include ha hab in
theorem bound (hp : ∀ᵐ r ∂μ a b, 0<p r)
    (ia : Integrable (fun r => p r/r^4) (μ a b))
    (ib : Integrable (fun r => r^2/p r) (μ a b))
    (hb : 0 < B a b p) :
    Real.log (b/a)^2 ≤ A a b p * B a b p ∧
    (Real.log (b/a)^2 = A a b p * B a b p ↔
      ∃ c : ℝ, 0<c ∧ ∀ᵐ r ∂μ a b, p r=c*r^3) := by
  let c := Real.log (b/a) / B a b p
  have hc : 0<c := div_pos (Real.log_pos ((one_lt_div ha).mpr hab)) hb
  have ic : Integrable (fun r => 1/r) (μ a b) := by
    have hh : ContinuousOn (fun x : ℝ => 1/x) (Icc a b) :=
      continuousOn_const.div continuousOn_id (fun _ hx => ne_of_gt (lt_of_lt_of_le ha hx.1))
    exact hh.integrableOn_Icc.mono_set Ioc_subset_Icc_self
  let g := fun r => p r/r^4 + c^2*(r^2/p r) - 2*c*(1/r)
  have ig : Integrable g (μ a b) := (ia.add (ib.const_mul (c^2))).sub (ic.const_mul (2*c))
  have sq : ∀ᵐ r ∂μ a b, g r = (p r-c*r^3)^2/(p r*r^4) := by
    filter_upwards [hp,pos a b ha] with r h hr
    dsimp [g]
    field_simp
    ring
  have nn : 0 ≤ᵐ[μ a b] g := by
    filter_upwards [hp,sq] with r h e
    change 0 ≤ g r
    rw [e]
    positivity
  have defect : (∫ r, g r ∂μ a b)*B a b p = A a b p*B a b p - Real.log (b/a)^2 := by
    dsimp [g]
    have hg : Integrable (fun r => p r/r^4 + c^2*(r^2/p r)) (μ a b) := ia.add (ib.const_mul (c^2))
    rw [integral_sub hg (ic.const_mul (2*c)),integral_add ia (ib.const_mul (c^2)),
        integral_const_mul,integral_const_mul,bandLog a b ha hab]
    change (A a b p + c^2*B a b p - 2*c*Real.log (b/a))*B a b p = _
    unfold c
    field_simp
    ring
  constructor
  · apply sub_nonneg.mp
    rw [← defect]
    exact mul_nonneg (integral_nonneg_of_ae nn) hb.le
  constructor
  · intro he
    have hg : (∫ r, g r ∂μ a b) = 0 :=
      (mul_eq_zero.mp (defect.trans (sub_eq_zero.mpr he.symm))).resolve_right hb.ne'
    refine ⟨c,hc,?_⟩
    filter_upwards [(integral_eq_zero_iff_of_nonneg_ae nn ig).mp hg, sq,hp,pos a b ha] with r z e h hr
    change g r = 0 at z
    rw [e] at z
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((div_eq_zero_iff.mp z).resolve_right (by positivity)))
  rintro ⟨k,hk,he⟩
  obtain ⟨e,f⟩ := cubic a b ha hab p k hk he
  rw [e,f]
  field_simp
  ring
#print axioms bound
#print axioms cubic
end
end Band
