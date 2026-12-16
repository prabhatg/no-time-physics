import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory
namespace Pole

-- Common finite gain and mass subtraction matching the low-frequency inverse
theorem derivative (J : ℝ → ℝ) (M C D : ℝ) (d : HasDerivAt J (-M) 0)
    (p : 0<J 0) :
    HasDerivAt (fun s => (1/J s - C)/D) (M/(J 0)^2/D) 0 := by
  simp only [one_div]
  convert (((d.inv p.ne').sub_const C).div_const D) using 1
  ring

theorem matching (J : ℝ → ℝ) (M C D : ℝ) (d : HasDerivAt J (-M) 0)
    (p : 0<J 0) (g : 0<D) :
    ((1/J 0-C)/D=0 ∧ HasDerivAt (fun s => (1/J s-C)/D) 3 0) ↔
    C=1/J 0 ∧ D=M/(3*(J 0)^2) := by
  have a := derivative J M C D d p
  constructor
  · rintro ⟨h,k⟩
    have c := (div_eq_zero_iff.mp h).resolve_right g.ne'
    have b := k.unique a
    refine ⟨(sub_eq_zero.mp c).symm,?_⟩
    field_simp at b ⊢
    linarith
  · rintro ⟨rfl,rfl⟩
    refine ⟨by simp,?_⟩
    convert a using 1
    have m : M ≠ 0 := by
      intro l
      rw [l] at g
      simp at g
    field_simp
    ring

-- Rigorous mean age comparison once the spatial measure is factored out.
theorem lag {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f w : Ω → ℝ) (fi : Integrable f μ) (wi : Integrable w μ)
    (i : Integrable (fun x => w x*f x) μ)
    (co : ∀ x y, 0 ≤ (w x-w y)*(f x-f y)) :
    (∫ x, w x ∂μ)*(∫ x, f x ∂μ) ≤ ∫ x, w x*f x ∂μ := by
  have l (x : Ω) : w x*(∫ y, f y ∂μ)+(∫ y, w y ∂μ)*f x ≤
      w x*f x+(∫ y, w y*f y ∂μ) := by
    have t := integral_mono ((fi.const_mul (w x)).add (wi.mul_const (f x)))
      ((integrable_const (w x*f x)).add i)
      (fun y => by dsimp; linarith [co x y])
    simp only [Pi.add_apply] at t
    rw [integral_add (fi.const_mul _) (wi.mul_const _),integral_add (integrable_const _) i,
        integral_const_mul,integral_mul_const, integral_const] at t
    simpa using t
  have t := integral_mono ((wi.mul_const (∫ y, f y ∂μ)).add (fi.const_mul (∫ y, w y ∂μ)))
    (i.add (integrable_const (∫ y, w y*f y ∂μ))) l
  simp only [Pi.add_apply] at t
  rw [integral_add (wi.mul_const _) (fi.const_mul _),integral_add i (integrable_const _),
    integral_const_mul, integral_mul_const,integral_const] at t
  simp at t
  linarith

#print axioms lag
#print axioms derivative
#print axioms matching
end Pole
namespace Pole
-- Comparing a scale y = exp(-age) with the bare row distribution.
theorem strictLag {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f w : Ω → ℝ) (fi : Integrable f μ) (wi : Integrable w μ)
    (i : Integrable (fun x => w x*f x) μ)
    (co : ∀ x y, 0 ≤ (w x-w y)*(f x-f y))
    (sep : ∀ x, ∃ A, 0 < μ A ∧ ∀ y ∈ A, 0 < (w x-w y)*(f x-f y)) :
    (∫ x, w x ∂μ)*(∫ x, f x ∂μ) < ∫ x, w x*f x ∂μ := by
  let F := ∫ x, f x ∂μ
  let W := ∫ x, w x ∂μ
  let P := ∫ x, w x*f x ∂μ
  have l (x : Ω) : 0 < w x*f x+P-w x*F-W*f x := by
    let g := fun y => (w x*f x+w y*f y-w x*f y)-w y*f x
    have gi : Integrable g μ :=
      (((integrable_const _).add i).sub (fi.const_mul _)).sub (wi.mul_const _)
    have gn : 0 ≤ g := by
      intro y
      change 0 ≤ (w x*f x+w y*f y-w x*f y)-w y*f x
      linarith [co x y]
    obtain ⟨A,p,s⟩ := sep x
    have sub : A ⊆ Function.support g := by
      intro y hy
      change (w x*f x+w y*f y-w x*f y)-w y*f x ≠ 0
      linarith [s y hy]
    have t := (integral_pos_iff_support_of_nonneg gn gi).mpr (p.trans_le (measure_mono sub))
    unfold g at t
    erw [integral_sub (((integrable_const (w x*f x)).add i).sub (fi.const_mul (w x))) (wi.mul_const (f x))] at t
    erw [integral_sub ((integrable_const (w x*f x)).add i) (fi.const_mul (w x))] at t
    erw [integral_add (integrable_const _) i,integral_const_mul,integral_mul_const,integral_const] at t
    rw [integral_const_mul] at t
    simpa [F,W,P] using t
  let k := fun x => w x*f x+P-w x*F-W*f x
  have ki : Integrable k μ := (((i.add (integrable_const P)).sub
    (wi.mul_const F))).sub (fi.const_mul W)
  have full : Function.support k = Set.univ := Set.eq_univ_of_forall (fun x => (l x).ne')
  have a := (integral_pos_iff_support_of_nonneg (show 0 ≤ k from fun x => (l x).le) ki).mpr
    (by rw [full,measure_univ]; exact zero_lt_one)
  unfold k at a
  erw [integral_sub ((i.add (integrable_const P)).sub (wi.mul_const F)) (fi.const_mul W)] at a
  erw [integral_sub (i.add (integrable_const P)) (wi.mul_const F)] at a
  erw [integral_add i (integrable_const P), integral_const_mul,integral_mul_const,integral_const] at a
  simp [F,W,P] at a
  linarith
#print axioms strictLag
end Pole
