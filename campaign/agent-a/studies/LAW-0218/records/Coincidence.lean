import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
open MeasureTheory Filter Topology
namespace Coincidence

-- u is the positive orbit radius |σ| off zero, μ is restricted to u≤1.
-- The kernel may also be a signed difference of local tests.
theorem off (μ : Measure ℝ) [IsFiniteMeasure μ] (F : ℕ → ℝ → ℝ)
    (t : ℕ → ℝ) (lim : Tendsto t atTop (𝓝 0))
    (pos : ∀ᵐ u ∂μ, 0 < u)
    (meas : ∀ j, AEStronglyMeasurable (F j) μ)
    (K : ℝ) (b : ∀ j u, ‖F j u‖ ≤ K)
    (shrink : ∀ j u, t j < u → F j u = 0) :
    Tendsto (fun j => ∫ u, F j u ∂μ) atTop (𝓝 0) := by
  have hz : (0:ℝ) = ∫ _ : ℝ, (0:ℝ) ∂μ := by simp
  have he := tendsto_integral_of_dominated_convergence (F:=F) (f:=fun _ => (0:ℝ))
    (fun _ => K) meas (integrable_const (μ:=μ) K)
    (fun j => Eventually.of_forall (b j))
    (by
      filter_upwards [pos] with u hu
      apply tendsto_const_nhds.congr'
      filter_upwards [lim.eventually (gt_mem_nhds hu)] with j hj
      exact (shrink j u hj).symm)
  rw [← hz] at he
  exact he

-- One null line with k members, when N is the total and k<N.
theorem perLine (N k : ℝ) (lo : 2 ≤ k) (hi : k ≤ N-1) :
    N-2 ≤ (k-1)*((k-1)*(N-k)) := by
  have e : N-2 ≤ (k-1)*(N-k) := by
    nlinarith [mul_nonneg (show 0≤k-2 by linarith) (show 0≤N-1-k by linarith)]
  exact e.trans (le_mul_of_one_le_left (by linarith) (by linarith))

-- A point belongs to lines with sum of (k-1) at most its null degree.
theorem perPoint (N m : ℝ) (hm : 1 ≤ m ∨ m=0) :
    m*(N-1-m) ≤ (N-2)*m := by
  rcases hm with h|h
  · nlinarith
  · simp [h]

-- I is the weighted incidence sum. Q counts unordered nonnull pairs.
theorem lineBound (N L Q I : ℝ) (hn : 2<N)
    (h1 : L*(N-2) ≤ I) (h2 : I ≤ (N-2)*(2*Q)) : L ≤ 2*Q := by
  apply le_of_mul_le_mul_right _ (show 0<N-2 by linarith)
  linarith

theorem boundedFlag (b : ℝ) (f q : ℕ → ℝ)
    (h : ∀ j, |f j - b| ≤ 2 * q j)
    (lim : Tendsto q atTop (𝓝 0)) : Tendsto f atTop (𝓝 b) := by
  have h' := lim.const_mul 2
  rw [mul_zero] at h'
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le
    (show Tendsto (fun j => b - 2*q j) atTop (𝓝 b) by simpa using tendsto_const_nhds.sub h')
    (show Tendsto (fun j => b + 2*q j) atTop (𝓝 b) by simpa using tendsto_const_nhds.add h')
    (fun j => by linarith [(abs_le.mp (h j)).1])
    (fun j => by linarith [(abs_le.mp (h j)).2])

-- λ is written r. A,B are readouts, O matched overlaps, D twice the edge count.
noncomputable def count (r p t : ℝ) := p*r*Real.pi*t^4/24
noncomputable def edges (r c p t : ℝ) := p^2*r*c*Real.pi^2*t^6/288

theorem efficiency (r c p q t : ℝ) (hr : 0<r) (hp : 0<p)
    (hq : 0<q) (ht : 0<t) :
    edges r c p t ^2 * count r q t /
      (count r p t ^3 * count r (p*q) t) = Real.pi*c^2/(6*r) := by
  unfold count edges
  have := Real.pi_pos
  field_simp
  ring

theorem chord (r c p t : ℝ) (hr : 0<r) (hp : 0<p)
    (hc : 0<c) (ht : 0<t) :
    count r p t ^2 / edges r c p t = r*t^2/(2*c) := by
  unfold count edges
  have := Real.pi_pos
  field_simp
  ring

theorem variance (n d : ℝ) (hd : 0≤d) (h : d ≤ 2*(n-1)) :
    d^2 ≤ 4*n*(n-1) := by
  nlinarith

#print axioms off
#print axioms boundedFlag
#print axioms efficiency
#print axioms chord
end Coincidence
