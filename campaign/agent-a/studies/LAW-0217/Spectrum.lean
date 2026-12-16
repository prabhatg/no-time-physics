import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
open MeasureTheory Filter Topology
namespace Spectrum
variable {Ω : Type*} [MeasurableSpace Ω]

-- Ω carries the variation of the off-diagonal measure, with its
-- complex phase included in each test. The atom has been separated.
theorem contact (μ : Measure Ω) (F : ℕ → Ω → ℂ) (g : Ω → ℝ)
    (a : ℂ) (ig : Integrable g μ)
    (meas : ∀ n, AEStronglyMeasurable (F n) μ)
    (cap : ∀ n, ∀ᵐ x ∂μ, ‖F n x‖ ≤ g x)
    (off : ∀ᵐ x ∂μ, Tendsto (fun n => F n x) atTop (𝓝 0)) :
    Tendsto (fun n => a + ∫ x, F n x ∂μ) atTop (𝓝 a) := by
  have h := tendsto_integral_of_dominated_convergence g meas ig cap off
  simpa using h.const_add a

theorem excludes (a : ℂ) (h : a ≠ 0) (w : ℕ → ℂ)
    (lim : Tendsto w atTop (𝓝 a)) (spec : ∀ n, w n = 0) : False := by
  have hz : Tendsto w atTop (𝓝 0) :=
    tendsto_const_nhds.congr' (Eventually.of_forall (fun n => (spec n).symm))
  exact h (tendsto_nhds_unique lim hz)

#print axioms contact
#print axioms excludes
end Spectrum
