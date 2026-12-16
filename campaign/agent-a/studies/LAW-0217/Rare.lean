import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Rare

theorem absorb (s a b : ℝ) (ha : 0<a) (h : b ≤ a) (hs : 0<s)
    (hit : 2 ≤ s*a*b) : 1 ≤ s*a^2 := by
  nlinarith [mul_le_mul_of_nonneg_left h (show 0≤s*a by positivity)]

theorem area (r d N : ℝ) (hr : 0<r) (hd : 0<d) (hc : d≤r)
    (pack : N*d^2 ≤ (r+d)^2) : N ≤ 4*r^2/d^2 := by
  rw [le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (r-d)]

theorem strip (s a b : ℝ) (ha : 0<a) (hb : 0<b) (hs : 0<s)
    (hit : 2 ≤ s*a*b) : s*a^2*b^2 ≤ s^2/2*a^3*b^3 := by
  nlinarith [mul_le_mul_of_nonneg_left hit (show 0≤s*a^2*b^2 by positivity)]

variable {Ω : Type*} [MeasurableSpace Ω]

-- μ may be the product height law with density a^3 b^3 w(a)w(b).
theorem tail (μ : Measure Ω) [IsFiniteMeasure μ] (u : Ω → ℝ)
    (meas : Measurable u) :
    Tendsto (fun n : ℕ => ∫ x, if (n:ℝ) ≤ u x then (1:ℝ) else 0 ∂μ)
      atTop (𝓝 0) := by
  let F := fun (n : ℕ) (x : Ω) => if (n:ℝ) ≤ u x then (1:ℝ) else 0
  have h : (0:ℝ) = ∫ _ : Ω, (0:ℝ) ∂μ := by simp
  conv_rhs => rw [h]
  refine tendsto_integral_of_dominated_convergence (F:=F) (fun _ => (1:ℝ))
    ?_ (integrable_const (μ:=μ) (1:ℝ)) ?_ ?_
  · intro n
    exact (Measurable.ite (measurableSet_le measurable_const meas)
      measurable_const measurable_const).aestronglyMeasurable
  · intro n
    filter_upwards with x
    dsimp [F]
    split <;> simp
  filter_upwards with x
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_gt_atTop (u x))] with n hn
  simp [F,not_le.mpr hn]

-- Demand d*s, active probability at most e*s^2. Arbitrary signs allowed.
theorem cost (μ : Measure Ω) (V Y : Ω → ℝ) (d e s : ℝ)
    (hd : 0<d) (he : 0<e) (hs : 0<s)
    (iv : Integrable (fun x => V x^2) μ)
    (iy : Integrable (fun x => Y x^2) μ)
    (mix : Integrable (fun x => V x*Y x) μ)
    (need : d*s ≤ ∫ x, V x*Y x ∂μ)
    (rare : (∫ x, Y x^2 ∂μ) ≤ e*s^2) :
    d^2 ≤ e*(∫ x, V x^2 ∂μ) := by
  let a := e*s
  have p := integral_mono (mix.const_mul (2*a*d))
    ((iv.const_mul (a^2)).add (iy.const_mul (d^2)))
    (show ∀ x, 2*a*d*(V x*Y x) ≤ a^2*V x^2+d^2*Y x^2 from by
      intro x
      nlinarith [sq_nonneg (a*V x-d*Y x)])
  simp only [Pi.add_apply] at p
  rw [integral_const_mul,integral_add (iv.const_mul _) (iy.const_mul _),
      integral_const_mul,integral_const_mul] at p
  unfold a at p
  apply le_of_mul_le_mul_left _ (show 0<e*s^2 by positivity)
  linarith [mul_le_mul_of_nonneg_left need (show 0≤2*(e*s)*d by positivity),
      mul_le_mul_of_nonneg_left rare (sq_nonneg d)]

theorem impossible (d W : ℝ) (hd : 0<d) (e : ℕ → ℝ)
    (low : ∀ i, d^2 ≤ e i*W) (small : Tendsto e atTop (𝓝 0)) : False := by
  have h := le_of_tendsto_of_tendsto tendsto_const_nhds (small.mul_const W)
    (Eventually.of_forall low)
  nlinarith
#print axioms strip
#print axioms tail
#print axioms cost
#print axioms impossible
end Rare
