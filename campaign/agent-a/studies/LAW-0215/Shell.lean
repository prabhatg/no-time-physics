import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Shell
noncomputable section
-- Reduction when t < sum of spatial magnitudes.
theorem reduce (t x y z : ℤ) (ht : 0<t)
    (causal : x^2+y^2+z^2 ≤ t^2) (outside : t < x+y+z) :
    let k := t-x-y-z
    0 < t+k ∧ t+k < t ∧
    (t+k)^2-(x+k)^2-(y+k)^2-(z+k)^2 = t^2-x^2-y^2-z^2 := by
  dsimp
  have h : (x+y+z)^2 ≤ 3*t^2 := by
    nlinarith [sq_nonneg (x-y), sq_nonneg (x-z), sq_nonneg (y-z)]
  refine ⟨?_,by linarith, by ring⟩
  by_contra! hn
  nlinarith [mul_nonneg (show 0≤x+y+z-2*t by linarith) (show 0≤x+y+z+2*t by linarith)]

theorem smooth (r f c p : ℝ) (hr : 0<r) (hc : 0<c) (hp : 0<p) :
    p * (2*r^3*f/(c*p)) * c /r^2 = 2*r*f := by field_simp; ring

theorem null (r d c : ℝ) (hr : 0<r) (hc : 0<c) :
    c/r^2 * (-d*12/(7*c)*r^2/(1+r)^2) = -d*12/7/(1+r)^2 := by
  field_simp; ring

-- Square of the off-diagonal update retains an exactly-null part.
theorem replica {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (r w : Ω → ℝ)
    (hr : ∀ x, 0<r x) (iw : Integrable (fun x => w x^2/r x^2) μ)
    (mean : (∫ x, w x/r x^2 ∂μ) ≠ 0) :
    0 < ∫ x, w x^2/r x^2 ∂μ := by
  have nonneg : ∀ x, 0 ≤ w x^2/r x^2 := fun x => by positivity
  by_contra! h
  have eq := le_antisymm h (integral_nonneg nonneg)
  have hz := (integral_eq_zero_iff_of_nonneg nonneg iw).mp eq
  apply mean
  have h' : (fun x => w x/r x^2) =ᵐ[μ] fun _ => (0:ℝ) := by
    filter_upwards [hz] with x hx
    have p := hr x
    change w x ^ 2 / r x ^ 2 = 0 at hx
    have e := (div_eq_zero_iff.mp hx).resolve_right (by positivity)
    simp [sq_eq_zero_iff.mp e]
  rw [integral_congr_ae h']
  simp

-- Unit spectral weights after t = Q/F.
theorem inverse (t q f : ℝ) (ht : 0<t) (hq : 0<q) (hf : 0<f) :
    t/(q+t*f)= (t/(t+q/f))/f := by
  field_simp
  ring
#print axioms reduce
#print axioms replica
#print axioms inverse
end
end Shell
