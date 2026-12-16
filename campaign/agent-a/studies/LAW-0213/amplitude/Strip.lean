import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
noncomputable section
namespace Forward
abbrev Strip := Set.Ioo (-1:ℝ) 1

theorem positive (w : Strip) (a b m : ℝ) (ha : 0≤a) (hb : 0≤b)
    (hs : a+b≤1) (hm : 0<m) :
    0 < a^2+b^2+2*w.val*a*b+(1-(a+b))*m := by
  have h : 0 < 1+w.val := by linarith [w.property.1]
  have t : 0 ≤ 2*(1+w.val)*a*b := by positivity
  by_cases e : a+b=1
  · by_cases l : a=0
    · subst a
      norm_num at e
      simp [e]
    by_cases r : b=0
    · subst b
      norm_num at e
      simp [e]
    have hp : 0 < a := lt_of_le_of_ne ha (Ne.symm l)
    have hq : 0 < b := lt_of_le_of_ne hb (Ne.symm r)
    have hpq : 0 < 2*(1+w.val)*a*b := by positivity
    nlinarith [sq_nonneg (a-b)]
  have e' : 0 < (1-(a+b))*m := mul_pos (sub_pos.mpr (lt_of_le_of_ne hs e)) hm
  nlinarith [sq_nonneg (a-b)]

variable {Y : Type} [TopologicalSpace Y] [MeasurableSpace Y] [OpensMeasurableSpace Y]
  [CompactSpace Y] (μ : Measure Y) [IsLocallyFiniteMeasure μ]

def param (a b m : Y → ℝ) (p q r : Strip × Y → ℝ) (w : Strip) (y : Y) : ℝ :=
  let d := (a y)^2+(b y)^2+2*w.val*(a y)*(b y)+(1-(a y+b y))*(m y)
  p (w,y)/d^2 - 2*q (w,y)/d - 6*r (w,y)*Real.log d

theorem regular (a b m : Y → ℝ) (p q r : Strip × Y → ℝ)
    (ca : Continuous a) (cb : Continuous b) (cm : Continuous m)
    (cp : Continuous p) (cq : Continuous q) (cr : Continuous r)
    (ha : ∀ y, 0 ≤ a y) (hb : ∀ y, 0 ≤ b y)
    (hs : ∀ y, a y + b y ≤ 1) (hm : ∀ y, 0 < m y) :
    Continuous (fun w => ∫ y, param a b m p q r w y ∂μ) := by
  letI : LocallyCompactSpace Strip := isOpen_Ioo.locallyCompactSpace
  have f : Continuous (Function.uncurry (param a b m p q r)) := by
    let D : Strip × Y → ℝ := fun v =>
      (a v.2)^2+(b v.2)^2+2*v.1.val*(a v.2)*(b v.2)+(1-(a v.2+b v.2))*(m v.2)
    have cd : Continuous D := by unfold D; fun_prop
    have nn : ∀ v, D v ≠ 0 := fun v =>
      ne_of_gt (positive _ _ _ _ (ha v.2) (hb v.2) (hs v.2) (hm v.2))
    exact ((cp.div (cd.pow 2) (fun v => pow_ne_zero 2 (nn v))).sub
      ((continuous_const.mul cq).div cd nn)).sub
      ((continuous_const.mul cr).mul (cd.log nn))
  simpa using continuous_parametric_integral_of_continuous (μ:=μ) f isCompact_univ

theorem noResidue (F : Strip → ℝ) (hf : Continuous F) (x : Strip) :
    Tendsto (fun w : Strip => (w.val-x.val)*F w) (𝓝 x) (𝓝 0) := by
  simpa using ((continuous_subtype_val.sub (continuous_const (y:=x.val))).mul hf).tendsto x

theorem poleGap (m P : ℝ) (hm : 0 < m) :
    Real.sqrt (4+P^2)-Real.sqrt (m^2+P^2) =
    (4-m^2)/(Real.sqrt (4+P^2)+Real.sqrt (m^2+P^2)) := by
  rw [eq_div_iff (by positivity : Real.sqrt (4+P^2)+Real.sqrt (m^2+P^2) ≠ 0)]
  nlinarith [Real.sq_sqrt (show 0 ≤ (4:ℝ)+P^2 by positivity),
    Real.sq_sqrt (show 0 ≤ m^2+P^2 by positivity)]

#print axioms regular
#print axioms noResidue
#print axioms poleGap
end Forward
