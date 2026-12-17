import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Ultraviolet

theorem vanishing {α : Type} [MeasurableSpace α] (μ : Measure α) [IsProbabilityMeasure μ]
    (t : α → ℝ) (pos : ∀ i, 0 < t i)
    (hm : ∀ n : ℕ, AEStronglyMeasurable (fun i => t i / (n + t i)) μ) :
    Tendsto (fun n : ℕ => ∫ i, t i / (n + t i) ∂μ) atTop (𝓝 0) := by
  have bd : ∀ n : ℕ, ∀ᵐ i ∂μ, ‖t i / (n + t i)‖ ≤ (1:ℝ) := by
    intro n
    filter_upwards with i
    have ht := pos i
    rw [Real.norm_eq_abs, abs_of_pos (by positivity), div_le_iff₀ (by positivity)]
    simp
  have lim : ∀ᵐ i ∂μ, Tendsto (fun n : ℕ => t i / (n + t i)) atTop (𝓝 0) := by
    filter_upwards with i
    apply tendsto_const_nhds.div_atTop
    apply tendsto_atTop_mono _ (tendsto_natCast_atTop_atTop (R := ℝ))
    intro n
    exact le_add_of_nonneg_right (pos i).le
  simpa using tendsto_integral_of_dominated_convergence
    (F := fun n : ℕ => fun i => t i / (n + t i)) (f := fun _ => (0:ℝ))
    (fun _ => 1) hm (integrable_const _) bd lim

theorem collapse (x k e : ℕ → ℝ) (a b : ℝ) (hb : 0 < b)
    (hx : Tendsto x atTop (𝓝 0)) (hp : ∀ n, 0 < x n)
    (hk : Tendsto k atTop atTop)
    (he : ∀ᶠ n in atTop, e n ≤ k n * (a - b / x n)) :
    Tendsto e atTop atBot := by
  have small := ((tendsto_const_nhds (x := a+1)).mul hx)
  rw [mul_zero] at small
  apply tendsto_atBot.2
  intro m
  filter_upwards [he, small.eventually (gt_mem_nhds hb),
    hk.eventually (eventually_ge_atTop 0), hk.eventually (eventually_ge_atTop (-m))]
    with n en hn h0 h1
  have h : a + 1 < b / x n := (lt_div_iff₀ (hp n)).2 hn
  exact en.trans ((mul_le_mul_of_nonneg_left (show a-b/x n ≤ -1 by linarith) h0).trans
    (by linarith))

theorem inverseMismatch (x c q : ℝ) (hx : 0<x) (hc : 0<c) (hq : 0<q)
    (hf : 0 < 1-c*q*x) : x < x/(1-c*q*x) := by
  rw [lt_div_iff₀ hf]
  nlinarith only [show 0 < c*q*x*x by positivity]
#print axioms vanishing
#print axioms collapse
#print axioms inverseMismatch
end Ultraviolet
