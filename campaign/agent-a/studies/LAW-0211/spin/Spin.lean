import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Set
open scoped Interval
noncomputable section
namespace Singlet

theorem determinant (a b c : ℝ) :
    (1+2*c+a*b)+(3*(a+b)-2*c) =
      2*(1+a)*(1+b)-(1-a)*(1-b) := by ring

-- The longitudinal deduction integrates to the complement of the density row.
def den (x c : ℝ) := 1 + x^2 - 2*x*c
def normDiff (x c : ℝ) :=
    (1+c)*(1-x)^2/(den x c)^2 - (1-c)/(den x c)

theorem angular (x : ℝ) (hx : 0 < x) (hne : x ≠ 1) :
    (∫ c in (-1:ℝ)..1, normDiff x c) = 0 := by
  have pos : ∀ c ∈ uIcc (-1:ℝ) 1, den x c ≠ 0 := by
    intro c hc
    rw [uIcc_of_le (by norm_num)] at hc
    apply ne_of_gt
    unfold den
    nlinarith only [sq_pos_of_ne_zero (sub_ne_zero.mpr hne), mul_le_mul_of_nonneg_left hc.2 hx.le]
  let g := fun c : ℝ => (c^2-1)/den x c
  have deriv : ∀ c ∈ uIcc (-1:ℝ) 1, HasDerivAt g (normDiff x c) c := by
    intro c hc
    have hd : HasDerivAt (den x) (-(2*x)) c := by
      unfold den
      simpa using (((hasDerivAt_id' c).const_mul (2*x)).const_sub (1+x^2))
    convert ((((hasDerivAt_id' c).pow 2).sub_const 1).div hd (pos c hc)) using 1
    unfold normDiff
    have hn := pos c hc
    field_simp
    unfold den
    ring
  have cont : ContinuousOn (normDiff x) (uIcc (-1:ℝ) 1) := by
    have hd : Continuous (den x) := by unfold den; fun_prop
    unfold normDiff
    exact ContinuousOn.sub
      (ContinuousOn.div (by fun_prop) (hd.pow 2).continuousOn
        (fun y h => pow_ne_zero 2 (pos y h)))
      (ContinuousOn.div (by fun_prop) hd.continuousOn pos)
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt deriv cont.intervalIntegrable]
  simp [g]

theorem current (e k s g : ℝ) (h : g^2-s^2=1) :
    (g*e)^2-(s*e)^2 = e^2 ∧ s*k*(g*e)-g*k*(s*e)=0 := by
  constructor
  · nlinarith only [congrArg (fun y : ℝ => y*e^2) h]
  · ring

theorem taper (a c z : ℝ) (ha : 0 < a) (hc : 0 ≤ c) (hz : 0 ≤ z)
    : 0 < a+z*c ∧ a/(a+z*c) ≤ 1 := by
  have t := mul_nonneg hz hc
  constructor
  · linarith
  · rw [div_le_iff₀ (by linarith)]
    linarith
#print axioms determinant
#print axioms angular
#print axioms current
#print axioms taper
end Singlet
