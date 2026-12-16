import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open MeasureTheory Filter
namespace Coherence
variable {Ω : Type} [MeasurableSpace Ω] {μ : Measure Ω}
theorem psd (w x y a b : ℝ) (hw : 0≤w) :
    0 ≤ a^2*(w*x^2)+2*a*b*(w*x*y)+b^2*(w*y^2) := by
  convert mul_nonneg hw (sq_nonneg (a*x+b*y)) using 1
  ring

theorem gram (w x y : Ω → ℝ) (pos : ∀ i, 0<w i)
    (ir : Integrable (fun i => w i*(x i)^2) μ)
    (im : Integrable (fun i => w i*x i*y i) μ)
    (ig : Integrable (fun i => w i*(y i)^2) μ)
    (R M G : ℝ) (hr : (∫ i, w i*(x i)^2 ∂μ)=R)
    (hm : (∫ i, w i*x i*y i ∂μ)=M)
    (hg : (∫ i, w i*(y i)^2 ∂μ)=G) (hR : 0<R) :
    M^2 ≤ R*G ∧ (M^2=R*G ↔ ∀ᵐ i ∂μ, R*y i=M*x i) := by
  let f := fun i => R^2*(w i*(y i)^2) - (2*R*M)*(w i*x i*y i) + M^2*(w i*(x i)^2)
  have fi : Integrable f μ :=
    ((ig.const_mul (R^2)).sub (im.const_mul (2*R*M))).add (ir.const_mul (M^2))
  have fac (i : Ω) : f i = w i*(R*y i-M*x i)^2 := by unfold f; ring
  have fp : 0 ≤ f := fun i => by
    change 0 ≤ f i
    rw [fac]
    exact mul_nonneg (pos i).le (sq_nonneg _)
  have val : (∫ i, f i ∂μ)=R*(R*G-M^2) := by
    unfold f
    have ii : Integrable (fun i => R^2*(w i*(y i)^2) - (2*R*M)*(w i*x i*y i)) μ := (ig.const_mul (R^2)).sub (im.const_mul (2*R*M))
    rw [integral_add ii (ir.const_mul (M^2)),
        integral_sub (ig.const_mul (R^2)) (im.const_mul (2*R*M)),
        integral_const_mul, integral_const_mul, integral_const_mul, hr, hm, hg]
    ring
  have nn : 0 ≤ ∫ i, f i ∂μ := integral_nonneg fp
  rw [val] at nn
  constructor
  · exact sub_nonneg.mp (nonneg_of_mul_nonneg_right nn hR)
  · constructor
    · intro eq
      have z : (∫ i, f i ∂μ)=0 := by rw [val,eq,sub_self,mul_zero]
      filter_upwards [(integral_eq_zero_iff_of_nonneg fp fi).mp z] with i hi
      change f i=0 at hi
      rw [fac] at hi
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp hi).resolve_left (pos i).ne'))
    · intro e
      have z : (∫ i, f i ∂μ)=0 := by
        apply integral_eq_zero_of_ae
        filter_upwards [e] with i hi
        change f i=0
        rw [fac,hi,sub_self]; ring
      rw [val] at z
      exact (sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_left hR.ne')).symm

theorem euclidean (q s : ℝ) (hq : 0<q) (hs : 0≤s) : 0<1/(s+q) := by positivity

theorem hidden (r g d : ℝ) (hr : 0<r) (hd : 0<d) :
   (r*g)^2<r*(g^2*r+d) := by nlinarith [mul_pos hr hd]

#print axioms psd
#print axioms gram
#print axioms euclidean
#print axioms hidden
end Coherence
