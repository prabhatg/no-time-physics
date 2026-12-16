import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Noise
variable {Ω : Type*} [MeasurableSpace Ω]

-- X is absolute weight in the bin, Y the occupancy flag.
theorem cost (μ : Measure Ω) (X Y : Ω → ℝ) (m p : ℝ)
    (hm : 0<m) (hp : 0<p)
    (ix : Integrable (fun x => X x^2) μ)
    (iy : Integrable (fun x => Y x^2) μ)
    (mix : Integrable (fun x => X x*Y x) μ)
    (need : m ≤ ∫ x, X x*Y x ∂μ)
    (rare : (∫ x, Y x^2 ∂μ) ≤ p) :
    m^2/p ≤ ∫ x, X x^2 ∂μ := by
  have h := integral_mono (mix.const_mul (2*p*m))
    ((ix.const_mul (p^2)).add (iy.const_mul (m^2)))
    (show ∀ x, 2*p*m*(X x*Y x) ≤ p^2*X x^2+m^2*Y x^2 from by
      intro x
      nlinarith [sq_nonneg (p*X x-m*Y x)])
  simp only [Pi.add_apply] at h
  rw [integral_const_mul,integral_add (ix.const_mul _) (iy.const_mul _),
      integral_const_mul,integral_const_mul] at h
  rw [div_le_iff₀ hp]
  apply le_of_mul_le_mul_left _ hp
  linarith [mul_le_mul_of_nonneg_left need (show 0≤2*p*m by positivity),
      mul_le_mul_of_nonneg_left rare (sq_nonneg m)]

-- Sum over disjoint chord bins even if many paths coexist in a single sample.
theorem budget (μ : Measure Ω) (X : ℕ → Ω → ℝ) (V : Ω → ℝ)
    (ix : ∀ i, Integrable (fun x => X i x^2) μ)
    (iv : Integrable (fun x => V x^2) μ)
    (cap : ∀ (S : Finset ℕ) x, ∑ i ∈ S, X i x ^ 2 ≤ V x ^ 2)
    (f : ℕ → ℝ) (pos : 0 ≤ f)
    (need : ∀ i, f i ≤ ∫ x, X i x^2 ∂μ) :
    Summable f := by
  apply summable_of_sum_le (c:=∫ x, V x^2 ∂μ) pos
  intro S
  refine (Finset.sum_le_sum (fun i (_ : i ∈ S) => need i)).trans ?_
  rw [← integral_finset_sum S (f:=fun i x => X i x ^ 2) (fun i _ => ix i)]
  exact integral_mono (integrable_finset_sum _ (fun i _ => ix i)) iv (cap S)

theorem vanishing (μ : Measure Ω) (V : Ω → ℝ) (hit : ℕ → Set Ω)
    (h : Integrable (fun x => V x^2) μ)
    (meas : ∀ i, MeasurableSet (hit i))
    (finite : ∀ᵐ x ∂μ, ∀ᶠ i in atTop, x ∉ hit i) :
    Tendsto (fun i => ∫ x, (hit i).indicator (fun y => V y^2) x ∂μ)
      atTop (𝓝 0) := by
  have key := tendsto_integral_of_dominated_convergence
    (F:=fun i => (hit i).indicator (fun x => V x^2)) (f:=fun _ => (0:ℝ))
    (fun x => V x^2) (fun i => (h.indicator (meas i)).aestronglyMeasurable)
    h (by
      intro i
      filter_upwards with x
      by_cases a : x ∈ hit i
      · simp [a,abs_of_nonneg (sq_nonneg (V x))]
      · simp [a,sq_nonneg]) (by
      filter_upwards [finite] with x hx
      exact tendsto_const_nhds.congr' (hx.mono (fun i h' => (Set.indicator_of_not_mem h' _).symm)))
  simpa using key

theorem strictRate (mass : ℝ) (pos : 0<mass) (p v : ℕ → ℝ)
    (low : ∀ i, mass^2 ≤ p i*v i)
    (nn : ∀ i, 0≤v i) (small : Tendsto v atTop (𝓝 0)) :
    Tendsto p atTop atTop := by
  refine tendsto_atTop.2 ?_
  intro y
  have h := small.const_mul y
  rw [mul_zero] at h
  filter_upwards [h.eventually (gt_mem_nhds (show (0:ℝ)<mass^2 by positivity))] with i hi
  by_contra! lt
  exact (not_lt_of_ge ((low i).trans (mul_le_mul_of_nonneg_right lt.le (nn i)))) hi

-- x=s/r², a³=h/r. P≤min(1,C*x*a^6) and x≥1/2 in the support.
theorem momentCap (x a C P : ℝ) (hx : 1/2 ≤ x) (ha : 0≤a)
    (hc : 1≤C) (one : P ≤ 1) (pair : P ≤ C*x*a^6) :
    P ≤ 4*C*x^2*a^4 := by
  have cp : 0 ≤ C := by linarith
  have xp : 0 ≤ x := by linarith
  by_cases sm : a ≤ 1
  · have u : a^6 ≤ a^4 := by
      rw [show 6=4+2 by rfl, pow_add]
      exact mul_le_of_le_one_right (by positivity) (by nlinarith)
    apply pair.trans
    calc
      _ ≤ C*x*a^4 := mul_le_mul_of_nonneg_left u (by positivity)
      _ ≤ _ := by
        have q := mul_le_mul_of_nonneg_right (show x≤4*x^2 by nlinarith) (show 0≤C*a^4 by positivity)
        linarith
  · have q : 1≤a^4 := one_le_pow₀ (le_of_not_ge sm)
    have h : 1≤4*C*x^2 := by nlinarith [mul_le_mul_of_nonneg_right hc (sq_nonneg x)]
    exact one.trans (one_le_mul_of_one_le_of_one_le h q)

#print axioms vanishing
#print axioms cost
#print axioms budget
#print axioms strictRate
#print axioms momentCap
end Noise
