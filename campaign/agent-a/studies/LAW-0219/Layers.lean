import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Filter Topology
namespace Layers
variable (r u : ℕ → ℝ)

noncomputable def cut (s : ℝ) (i : ℕ) :=
  if r i ^2 ≤ 2*s then u i ^3 else 0

theorem cube (hu : ∀ i, 0 ≤ u i) (summ : Summable u) :
    Summable (fun i => u i ^3) := by
  apply Summable.of_nonneg_of_le (fun i => pow_nonneg (hu i) 3) _ (summ.mul_left ((∑' j, u j)^2))
  intro i
  have h := summ.le_tsum i (fun j _ => hu j)
  simpa [pow_succ] using mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (hu i) h 2) (hu i)

theorem tail (hr : ∀ i, 0 < r i) (hu : ∀ i, 0 ≤ u i) (summ : Summable u)
    (s : ℕ → ℝ) (hs : Tendsto s atTop (𝓝 0)) :
    Tendsto (fun n => ∑' i, cut r u (s n) i) atTop (𝓝 0) := by
  have t := tendsto_tsum_of_dominated_convergence (cube u hu summ)
    (f:=fun n i => cut r u (s n) i) (g:=fun _ => (0:ℝ))
    (by
      intro i
      apply tendsto_const_nhds.congr'
      filter_upwards [hs.eventually (gt_mem_nhds (show 0 < r i ^2/2 by have := hr i; positivity))] with n hn
      simp [cut, show ¬r i^2 ≤ 2*s n by linarith])
    (by
      filter_upwards with n i
      have h := hu i
      simp only [cut,Real.norm_eq_abs]
      split
      · exact le_of_eq (abs_of_nonneg (by positivity))
      · rw [abs_zero]; positivity)
  simpa using t

theorem bound (hu : ∀ i, 0 ≤ u i) (summ : Summable u)
    (s C : ℝ) (hs : 0 < s) (hc : 0<C) (p : ℕ → ℝ)
    (hp : ∀ i, 0 ≤ p i)
    (assumeCap : ∀ i, p i ≤ C*s*cut r u s i*r i ^4) :
    (∑' i, p i) ≤ 4*C*s^3*(∑' i, cut r u s i) := by
  have cutpos : ∀ i, 0 ≤ cut r u s i := by
    intro i; have := hu i; unfold cut; split <;> positivity
  have conv : Summable (cut r u s) := by
    apply Summable.of_nonneg_of_le cutpos _ (cube u hu summ)
    intro i; have := hu i; unfold cut; split <;> first | exact le_rfl | positivity
  have dom : ∀ i, p i ≤ 4*C*s^3*cut r u s i := by
    intro i
    apply (assumeCap i).trans
    unfold cut
    split
    next h =>
      have a : r i ^4 ≤ (2*s)^2 := by
        rw [show 4=2*2 by norm_num, pow_mul]
        exact pow_le_pow_left₀ (sq_nonneg _) h _
      have := hu i
      exact (mul_le_mul_of_nonneg_left a (show 0≤C*s*u i^3 by positivity)).trans_eq (by ring)
    next => simp
  rw [← tsum_mul_left]
  exact (Summable.of_nonneg_of_le hp dom (conv.mul_left _)).tsum_le_tsum dom (conv.mul_left _)

theorem little (hr : ∀ i, 0 < r i) (hu : ∀ i, 0 ≤ u i) (summ : Summable u)
    (s P : ℕ → ℝ) (C U : ℝ) (pos : ∀ n, 0<s n) (lim : Tendsto s atTop (𝓝 0))
    (hU : 0<U) (hp : ∀ n, 0 ≤ P n)
    (h : ∀ n, P n*U ≤ 4*C*s n^3*(∑' i, cut r u (s n) i)) :
    Tendsto (fun n => P n / (s n)^3) atTop (𝓝 0) := by
  have t := ((tail r u hr hu summ s lim).const_mul (4*C)).div_const U
  rw [mul_zero,zero_div] at t
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds t ?_ ?_
  · intro n; exact div_nonneg (hp n) (by have := pos n; positivity)
  · intro n
    rw [div_le_div_iff₀ (by have := pos n; positivity) hU]
    exact (h n).trans_eq (by ring)

-- Stochastically continuous stationary scalar on a null line, boost-invariant increments.
theorem frozen (d : ℝ → ℝ) (a : ℝ) (h : ContinuousAt d 0)
    (hz : d 0 = 0) (inv : ∀ t : ℝ, 0<t → d (t*a) = d a) : d a = 0 := by
  have t : Tendsto (fun x : ℝ => x*a) (𝓝[>] 0) (𝓝 0) := by
    simpa using (tendsto_nhdsWithin_of_tendsto_nhds
      (s:=Set.Ioi (0:ℝ)) ((continuous_id.mul continuous_const).tendsto (0:ℝ)) :
        Tendsto (fun x : ℝ => x*a) (𝓝[>] 0) (𝓝 (0*a)))
  have e := h.tendsto.comp t
  rw [hz] at e
  exact tendsto_nhds_unique tendsto_const_nhds
    (e.congr' (by filter_upwards [self_mem_nhdsWithin] with x hx; exact inv x hx))

#print axioms cube
#print axioms tail
#print axioms bound
#print axioms little
#print axioms frozen
end Layers
