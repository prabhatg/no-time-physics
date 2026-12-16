import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Gate
noncomputable section

def U (t q : ℝ) := q/(t+q)
def D (t q m : ℝ) := q*(t-m)^2/((t+q)*(m+q)^2)
def K (t h : ℝ) := 4*U t h - U t (4*h)
theorem tangent (t q m : ℝ) (ht : 0≤t) (hq : 0<q) (hm : 0≤m) :
    U t q = U m q + (-q/(m+q)^2)*(t-m) + D t q m := by
  unfold U D
  field_simp
  ring

theorem quadratic (x y z t : ℝ) (hx : 0<x) (hz : 0<z)
    (hy : 0<y ∨ y^2<4*x*z) (ht : 0≤t) : 0 ≤ z*t^2+y*t+x := by
  rcases hy with h|h
  · positivity
  · apply nonneg_of_mul_nonneg_right _ hz
    nlinarith [sq_nonneg (2*z*t+y)]

theorem dominate (t q h m M a e C : ℝ)
    (ht : 0≤t) (hq : 0<q) (hh : 0<h) (hm : 0≤m)
    (ha : a=(m+q)^2/(m+h)^2) (he : e=(m+q)^2/(m+4*h)^2) (hc : C=4*h/q)
    (poly : 0 ≤ (M-C*(a-e))*t^2 +
      (5*h*M-C*(a*(4*h+q)-e*(h+q)))*t +
      (4*h*h*M-C*q*(4*a-e)*h)) :
    4*D t h m - D t (4*h) m ≤ M*D t q m := by
  have red : 4*D t h m - D t (4*h) m =
      C*(t+q)*(a/(t+h)-e/(t+4*h))*D t q m := by
    rw [ha,he,hc]
    unfold D
    field_simp
    ring
  rw [red]
  apply mul_le_mul_of_nonneg_right _ (by unfold D; positivity)
  rw [div_sub_div _ _ (by positivity : t+h ≠ 0) (by positivity : t+4*h ≠ 0), ← mul_div_assoc]
  apply (div_le_iff₀ (by positivity)).mpr
  linarith

variable {X : Type} [MeasurableSpace X] {μ : Measure X} [IsFiniteMeasure μ]
variable {t : X → ℝ} {m q h M b : ℝ}

theorem bounded (ht : ∀ x, 0 ≤ t x) (hi : Integrable t μ) (hq : 0<q) :
    Integrable (fun x => U (t x) q) μ := by
  apply (integrable_const (μ := μ) (1:ℝ)).mono'
  · unfold U
    exact (aemeasurable_const.div (hi.aemeasurable.add aemeasurable_const)).aestronglyMeasurable
  filter_upwards with x
  have p := ht x
  unfold U
  rw [Real.norm_eq_abs, abs_of_pos (by positivity : 0<q/(t x+q)), div_le_iff₀ (by positivity)]
  linarith

theorem residual (ht : ∀ x, 0 ≤ t x) (hi : Integrable t μ)
    (hm : 0≤m) (hq : 0<q) (mass : μ.real Set.univ = b)
    (mean : (∫ x, t x ∂μ) = b*m) :
    Integrable (fun x => D (t x) q m) μ ∧
    (∫ x, D (t x) q m ∂μ) = (∫ x, U (t x) q ∂μ) - b*U m q := by
  have eq : (fun x => D (t x) q m) = fun x =>
      U (t x) q - (U m q + (-q/(m+q)^2)*(t x-m)) := by
    funext x
    linarith [tangent _ _ _ (ht x) hq hm]
  have iu := bounded ht hi hq
  have id : Integrable (fun x => t x - m) μ := hi.sub (integrable_const m)
  have ia := id.const_mul (-q/(m+q)^2)
  have il : Integrable (fun x => U m q + (-q/(m+q)^2)*(t x-m)) μ := (integrable_const (U m q)).add ia
  rw [eq]
  refine ⟨iu.sub il, ?_⟩
  rw [integral_sub iu il, integral_add (integrable_const _) ia, integral_const_mul,
    integral_sub hi (integrable_const _), integral_const, integral_const, mass, mean]
  simp

theorem jensen (ht : ∀ x, 0 ≤ t x) (hi : Integrable t μ)
    (hm : 0≤m) (hq : 0<q) (mass : μ.real Set.univ = b)
    (mean : (∫ x, t x ∂μ) = b*m) :
    b*U m q ≤ ∫ x, U (t x) q ∂μ := by
  apply sub_nonneg.mp
  rw [← (residual ht hi hm hq mass mean).2]
  apply integral_nonneg
  intro x
  have hx := ht x
  change 0 ≤ D (t x) q m
  unfold D
  positivity

theorem integrated (ht : ∀ x, 0 ≤ t x) (hi : Integrable t μ)
    (hm : 0≤m) (hq : 0<q) (hh : 0<h) (mass : μ.real Set.univ = b)
    (mean : (∫ x, t x ∂μ) = b*m)
    (dom : ∀ r : ℝ, 0 ≤ r → 4*D r h m - D r (4*h) m ≤ M*D r q m) :
    (∫ x, K (t x) h ∂μ) ≤ b*K m h + M*((∫ x, U (t x) q ∂μ)-b*U m q) := by
  have h4 : 0<4*h := by positivity
  obtain ⟨i1,e1⟩ := residual ht hi hm hq mass mean
  obtain ⟨i2,e2⟩ := residual ht hi hm hh mass mean
  obtain ⟨i3,e3⟩ := residual ht hi hm h4 mass mean
  have v := integral_mono ((i2.const_mul 4).sub i3) (i1.const_mul M) (fun x => dom _ (ht x))
  simp only [Pi.sub_apply] at v
  rw [integral_sub (i2.const_mul 4) i3, integral_const_mul, integral_const_mul,
    e1, e2, e3] at v
  unfold K
  rw [integral_sub ((bounded ht hi hh).const_mul 4) (bounded ht hi h4), integral_const_mul]
  linarith

theorem exclusion (ht : ∀ x, 0 ≤ t x) (hi : Integrable t μ)
    (hm : 0≤m) (hq : 0<q) (hh : 0<h) (mass : μ.real Set.univ = b)
    (mean : (∫ x, t x ∂μ) = b*m)
    (dom : ∀ r : ℝ, 0 ≤ r → 4*D r h m - D r (4*h) m ≤ M*D r q m)
    (B pu pk : ℝ) (hmul : 0≤M)
    (num : pk + b*K m h + M*(B/101-(pu+b*U m q)) < B/20)
    (first : pu + (∫ x, U (t x) q ∂μ) ≤ B/101) :
    pk + (∫ x, K (t x) h ∂μ) < B/20 := by
  linarith [integrated ht hi hm hq hh mass mean dom, mul_le_mul_of_nonneg_left first hmul]

theorem paired (t h : ℝ) (ht : 0≤t) (hh : 0<h) :
    K t h = 12*h^2/((t+h)*(t+4*h)) := by
  unfold K U
  field_simp
  ring

theorem rising (t x y : ℝ) (ht : 0≤t) (hx : 0<x) (hy : x≤y) :
    U t x ≤ U t y ∧ K t x ≤ K t y := by
  have hp := lt_of_lt_of_le hx hy
  constructor
  · unfold U
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  · rw [paired t x ht hx, paired t y ht hp,
        div_le_div_iff₀ (by positivity) (by positivity)]
    have rhs : 0 ≤ 12*t*(y-x)*(t*(x+y)+5*x*y) := by
      have h := sub_nonneg.mpr hy
      positivity
    linarith

#print axioms dominate
#print axioms jensen
#print axioms integrated
#print axioms exclusion
#print axioms rising
end
end Gate
