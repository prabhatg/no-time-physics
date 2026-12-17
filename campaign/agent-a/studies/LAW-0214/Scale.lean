import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology
namespace Scale
noncomputable section

-- Jensen's lower bound between ANY two squared momenta q and k.
def proj (x r : ℝ) := x/(r+(1-r)*x)
theorem supporting (x m r : ℝ) (_hx : 0≤x) (hx' : x≤1) (_hm : 0≤m)
    (hm' : m≤1) (hr : 1≤r) :
    proj m r + r/(r+(1-r)*m)^2*(x-m) ≤ proj x r := by
  have hp : 0<r+(1-r)*x := by nlinarith
  have hq : 0<r+(1-r)*m := by nlinarith
  unfold proj
  rw [show m/(r+(1-r)*m)+r/(r+(1-r)*m)^2*(x-m) =
        (m*(r+(1-r)*m)+r*(x-m))/(r+(1-r)*m)^2 by field_simp; ring,
      div_le_div_iff₀ (by positivity) hp]
  nlinarith [show 0 ≤ r*(r-1)*(x-m)^2 by
    have := sub_nonneg.mpr hr
    have : 0 ≤ r := by linarith
    positivity]

theorem component (q t r : ℝ) (hq : 0<q) (ht : 0≤t) (hr : 1≤r) :
    t/(t+r*q)=proj (t/(t+q)) r := by
  have hp : 0<r := by linarith
  have eq : r+(1-r)*(t/(t+q))=(t+r*q)/(t+q) := by field_simp; ring
  unfold proj
  rw [eq]
  field_simp

variable {Ω : Type*} [MeasurableSpace Ω]
theorem transfer (μ : Measure Ω) [IsProbabilityMeasure μ] (x : Ω → ℝ)
    (m r : ℝ) (hr : 1≤r) (hx : ∀ i, 0≤x i ∧ x i≤1)
    (hm : 0≤m) (hm' : m≤1) (ix : Integrable x μ)
    (ip : Integrable (fun i => proj (x i) r) μ) (cal : m ≤ ∫ i, x i ∂μ) :
    proj m r ≤ ∫ i, proj (x i) r ∂μ := by
  let b := r/(r+(1-r)*m)^2
  have ib : Integrable (fun i => b * (x i - m)) μ := (ix.sub (integrable_const m)).const_mul b
  have h := integral_mono ((integrable_const (proj m r)).add ib) ip
    (fun i => supporting _ _ _ (hx i).1 (hx i).2 hm hm' hr)
  simp only [Pi.add_apply, Pi.sub_apply] at h
  rw [integral_add (integrable_const _) ib, integral_const_mul,
    integral_sub ix (integrable_const m)] at h
  simp at h
  have hb : 0≤b := div_nonneg (by linarith) (sq_nonneg _)
  linarith [mul_nonneg hb (sub_nonneg.mpr cal)]

theorem double (x : ℝ) (lo : 0≤x) (hi : x≤1) :
    x^2 ≤ 2*(2*proj x 2-x) := by
  have h : 0 < 2+(1-2)*x := by linarith
  unfold proj
  field_simp
  rw [le_div_iff₀ h]
  nlinarith [pow_nonneg lo 3]

-- Difference for a shifted response H(q) = q X(q) = M - residual(q).
-- We use integer q. Any claimed equality for all q must hold here.
theorem envelope (q y k z : ℝ) (hq : 0<q) (hy : 0≤y) (hk : 0≤k)
    (a : z ≤ q*y) (b : q*z ≤ k^2*y^3) : z ≤ k*y^2 := by
  by_cases h : q ≤ k*y
  · nlinarith [mul_le_mul_of_nonneg_right h hy]
  apply le_of_mul_le_mul_left _ hq
  nlinarith [mul_le_mul_of_nonneg_right (le_of_not_ge h) (show 0≤k*y^2 by positivity)]

theorem mixed (μ : Measure Ω) (y : Ω → ℝ) (f : ℕ → Ω → ℝ) (k : ℝ)
    (hk : 0≤k) (hy : ∀ i, 0≤y i) (iy : Integrable (fun i => (y i)^2) μ)
    (mf : ∀ n, AEStronglyMeasurable (f n) μ)
    (bounds : ∀ n i, 0≤f n i ∧ f n i ≤ ((n:ℝ)+1)*y i ∧
      ((n:ℝ)+1)*f n i ≤ k^2*(y i)^3) :
    Tendsto (fun n => ∫ i, f n i ∂μ) atTop (𝓝 0) := by
  have e : (0:ℝ) = ∫ _ : Ω, (0:ℝ) ∂μ := by simp
  rw [e]
  refine tendsto_integral_of_dominated_convergence
    (F := f) (fun i => k*(y i)^2) mf (iy.const_mul k) ?_ ?_
  · intro n
    filter_upwards with i
    obtain ⟨a,b,c⟩ := bounds n i
    rw [Real.norm_eq_abs, abs_of_nonneg a]
    exact envelope _ _ _ _ (by positivity) (hy i) hk b c
  filter_upwards with i
  have ha : Tendsto (fun n : ℕ => (n:ℝ)+1) atTop atTop :=
    tendsto_atTop_add_const_right _ 1 tendsto_natCast_atTop_atTop
  have hb : Tendsto (fun n : ℕ => k^2*(y i)^3/((n:ℝ)+1)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop ha
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds hb (fun n => (bounds n i).1)
    (fun n => (le_div_iff₀ (by positivity)).mpr (by rw [mul_comm]; exact (bounds n i).2.2))

theorem obstruction (M : ℝ) (hM : 0<M) (u v e : ℕ → ℝ)
    (lim : Tendsto u atTop (𝓝 M)) (small : Tendsto e atTop (𝓝 0))
    (cap : ∀ n : ℕ, ((n:ℝ)+1)*(v n-u n) ≤ e n)
    (positive : ∀ n, u n ^2 ≤ 2*(((n:ℝ)+1)*(v n-u n))) : False := by
  have h := le_of_tendsto_of_tendsto (lim.pow 2) (small.const_mul 2)
    (Eventually.of_forall (fun n => (positive n).trans (mul_le_mul_of_nonneg_left (cap n) (by norm_num : (0:ℝ)≤2))))
  nlinarith
#print axioms transfer
#print axioms mixed
#print axioms obstruction
end
end Scale

namespace Scale
open MeasureTheory
-- On a cone with exponential damping absorbed in the positive measure.
theorem cone {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]
    (b : Ω → ℝ) (K volume : ℝ) (hk : 0≤K) (vol : μ.real Set.univ ≤ volume)
    (meas : AEStronglyMeasurable b μ) (bound : ∀ i, |b i| ≤ K) :
    |∫ i, b i ∂μ| ≤ volume*K := by
  have hi : Integrable b μ := (integrable_const K).mono' meas (by
    filter_upwards with i
    simpa [Real.norm_eq_abs] using bound i)
  rw [← Real.norm_eq_abs]
  apply le_trans (norm_integral_le_integral_norm _)
  apply le_trans (integral_mono hi.norm (integrable_const K) (by
    intro i
    simpa [Real.norm_eq_abs] using bound i))
  rw [integral_const, smul_eq_mul]
  exact mul_le_mul_of_nonneg_right vol hk

theorem finiteLayer (A C q u v : ℝ) (ha : 0<A) (hq : 0<q)
    (near : C < q^2*A/2) (far : 10*C < q*A^2)
    (one : |u-A| ≤ C/q^2) (two : |v-A| ≤ C/(2*q)^2)
    (pos : u^2 ≤ 2*(q*(v-u))) : False := by
  have h := (le_div_iff₀ (by positivity : 0<q^2)).mp (neg_le.mp (abs_le.mp one).1)
  have j := (le_div_iff₀ (by positivity : 0<(2*q)^2)).mp (abs_le.mp two).2
  have low : A/2 < u := by
    apply lt_of_mul_lt_mul_right _ (by positivity : 0 ≤ q^2)
    linarith
  have e : A^2/4 < u^2 := by nlinarith
  linarith [mul_lt_mul_of_pos_left e hq, mul_le_mul_of_nonneg_left pos hq.le]
#print axioms cone
#print axioms finiteLayer
end Scale
