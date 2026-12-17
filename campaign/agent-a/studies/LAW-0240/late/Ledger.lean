import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
open MeasureTheory Filter Topology Real
namespace Late

-- L01. Normalize b to M_ind² ℓ². The first assertion relaxes all negative
-- vector terms and even allows three sterile Weyl fields.
theorem gravityBudget (b j : ℝ) (h : 3.14 < π) (u : π < 3.15) (hj : j^2 ≤ 32*π^2)
    (hbudget : 96*π^2*b ≤ 52*j) :
    b < 1 ∧ (0.0132:ℝ) < (4+45-4*12)/(24*π) ∧ (4+45-4*12)/(24*π) < 0.0133 := by
  have h2 : 3.14^2 < π^2 := by nlinarith
  have hp : 0 < 24*π := by linarith
  refine ⟨?_, (lt_div_iff₀ hp).2 ?_, (div_lt_iff₀ hp).2 ?_⟩
  · by_contra! bad
    have f : 96 * π^2 ≤ 52*j :=
      (le_mul_of_one_le_right (by positivity) bad).trans hbudget
    have q : (96 * π^2)^2 ≤ (52*j)^2 := by gcongr
    nlinarith [mul_pos (sq_pos_of_pos pi_pos) (sub_pos.mpr h2)]
  · linarith
  · linarith

-- L02. v and e are the variance and total Casimir after fixed factors.
theorem locality (p h v e : ℝ) (hp : 0 ≤ p) (hh : 0 < h)
    (hv : p^2 ≤ v * h^12) (he : e*h^8 ≤ p^3) :
    0 ≤ v ∧ e ≤ v*√v*h^10 := by
  have v0 := nonneg_of_mul_nonneg_left ((sq_nonneg p).trans hv) (by positivity)
  have p1 : p ≤ √v * h^6 := by
    apply le_of_sq_le_sq
    · rw [mul_pow, Real.sq_sqrt v0, ← pow_mul]
      exact hv
    · positivity
  refine ⟨v0, ?_⟩
  apply le_of_mul_le_mul_right _ (show 0 < h^8 by positivity)
  calc
    _ ≤ p^3 := he
    _ = p^2 * p := by ring
    _ ≤ (v*h^12) * (√v*h^6) := mul_le_mul hv p1 hp (by positivity)
    _ = _ := by ring

-- L03. Reflection flips mixed coefficients. Axis exchange sends diagonals to each other.
theorem axes {ι : Type} [DecidableEq ι] (u : ι) (A : ι → ι → ℝ)
    (flip : ∀ i j, i ≠ j → A i j = - A i j)
    (swap : ∀ i j, A i i = A j j) (positive : 0 < A u u) :
    (∀ i j, A i j = if i = j then A u u else 0) ∧ (∀ i, A i i / A u u = 1) := by
  constructor
  · intro i j
    by_cases e : i = j
    · simp [e, swap j u]
    · rw [if_neg e]
      linarith [flip i j e]
  · intro i
    rw [swap i u, div_self positive.ne']

-- L04. A score above the error-adjusted threshold gives a quantitative gap.
theorem gapFailure (r edge pole ref : ℝ) (pos : 0 < ref)
    (fit : edge-pole = r*ref) (margin : 1.0322 - 0.0001 ≤ r) :
    1.032*ref < edge-pole := by
  rw [fit]
  exact mul_lt_mul_of_pos_right (by linarith) pos

-- L05. Combined limit. DCT and energy-limit proof adapted from LAW-0210/Ultraviolet.lean.
theorem photon {α : Type} [MeasurableSpace α] (μ : Measure α) [IsProbabilityMeasure μ]
    (t : α → ℝ) (pos : ∀ i, 0 < t i)
    (hm : ∀ n : ℕ, AEStronglyMeasurable (fun i => t i / (n + t i)) μ)
    (x k e : ℕ → ℝ) (a b : ℝ) (hb : 0 < b)
    (defx : ∀ n, x n = ∫ i, t i / (n + t i) ∂μ) (hp : ∀ n, 0 < x n)
    (hk : Tendsto k atTop atTop)
    (he : ∀ᶠ n in atTop, e n ≤ k n * (a - b / x n)) :
    Tendsto e atTop atBot := by
  have hx : Tendsto x atTop (𝓝 0) := by
    rw [funext defx]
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

-- L06. Two reciprocal blocks with the same pole residues but unequal loop weights.
theorem multiplicity (x light heavy : ℝ) :
    4*(1/2)*(light*((1/2)*x))+heavy*x = light*x+4*(1/2)*(heavy*((1/2)*x)) ∧
    4/(1/4:ℝ)^2+1=65 ∧ 1/(1/4:ℝ)^2+4=20 := by
  exact ⟨by ring, by norm_num, by norm_num⟩

-- L07. LAW-0222/Cone.lean supplies the integral evaluation and estimate.
noncomputable def density (y t : ℝ) := t/(1-y*t)
private theorem smooth (y : ℝ) (hy : y<1) (h : 0≤y) (t : ℝ) (ht : t ∈ Set.uIcc (0:ℝ) 1) :
    0 < 1-y*t := by
  rw [Set.uIcc_of_le zero_le_one] at ht
  nlinarith [ht.2]

private theorem volume (y : ℝ) (h : 0<y) (hy : y<1) :
    (∫ t in (0:ℝ)..1, density y t) = (-log (1-y)-y)/y^2 := by
  let F := fun t : ℝ => (-log (1-y*t)-y*t)/y^2
  have e : (∫ t in (0:ℝ)..1, density y t) = F 1 - F 0 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro t ht
      have p := smooth y hy h.le t ht
      have g := (hasDerivAt_id' t).const_mul y
      convert ((((g.const_sub 1).log p.ne').neg.sub g).div_const (y^2)) using 1
      unfold density
      field_simp
      ring
    · apply ContinuousOn.intervalIntegrable
      intro t ht
      exact continuousWithinAt_id.div (continuousWithinAt_const.sub (continuousWithinAt_const.mul
        continuousWithinAt_id)) (smooth y hy h.le t ht).ne'
  simpa [F] using e

theorem age (y z : ℝ) (h : 0<y) (k : y<z) (l : z<1) :
    (-log (1-y)-y)/y^2 + (z-y)/3 ≤ (-log (1-z)-z)/z^2 := by
  have i (a : ℝ) (ha : 0<a) (hb : a<1) : IntervalIntegrable (density a) MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    intro t ht
    exact continuousWithinAt_id.div (continuousWithinAt_const.sub (continuousWithinAt_const.mul
      continuousWithinAt_id)) (smooth a hb ha.le t ht).ne'
  have j : IntervalIntegrable (fun t : ℝ => (z-y)*t^2) MeasureTheory.volume 0 1 :=
    (continuous_const.mul (continuous_id.pow 2)).intervalIntegrable _ _
  have u : (∫ t in (0:ℝ)..1, (z-y)*t^2) = (z-y)/3 := by
    rw [intervalIntegral.integral_const_mul,integral_pow]
    norm_num
    ring
  rw [← volume y h (k.trans l),← volume z (h.trans k) l,← u,
      ← intervalIntegral.integral_add (i y h (k.trans l)) j]
  apply intervalIntegral.integral_mono_on zero_le_one ((i y h (k.trans l)).add j) (i z (h.trans k) l)
  intro t ht
  have p : 0 < 1-y*t := by nlinarith [ht.2]
  have q : 0 < 1-z*t := by nlinarith [ht.2]
  have r : (1-y*t)*(1-z*t) ≤ 1 :=
    (mul_le_of_le_one_left q.le (by nlinarith [ht.1])).trans (by nlinarith [ht.1])
  have a := mul_le_mul_of_nonneg_left r (show 0 ≤ (z-y)*t^2 from
    mul_nonneg (sub_nonneg.mpr k.le) (sq_nonneg t))
  change t/(1-y*t)+(z-y)*t^2 ≤ t/(1-z*t)
  field_simp
  rw [div_le_div_iff₀ p q]
  linarith


-- L08. Arbitrary pulse profiles and independent nonnegative invisible Maxwell stress.
theorem fluxSet {ι : Type} (f S : ι → ℝ) (K : ℝ) (p : 0<K) :
    (∃ h : ι → ℝ, ∀ i, 0 ≤ h i ∧ K*(f i+h i)=S i) ↔
      ∀ i, K*f i ≤ S i := by
  constructor
  · rintro ⟨h,w⟩ i
    nlinarith [(w i).2, mul_nonneg p.le (w i).1]
  · intro h
    refine ⟨fun i => (S i-K*f i)/K, ?_⟩
    intro i
    refine ⟨div_nonneg (sub_nonneg.mpr (h i)) p.le, ?_⟩
    field_simp
    ring

-- L09. Given the interval variance upper bound, realize every allowed K by
-- assigning a common visible fraction r of the normalized source S.
theorem pulseCapacity (K V J : ℝ) (kp : 0<K) (vp : 0<V) (jp : 0<J) :
    K ≤ J/V ↔ ∃ r : ℝ, 0<r ∧ r≤1 ∧ r*J=K*V ∧
      ∀ S : ℝ, 0≤S → 0≤(1-r)*S/K ∧ K*(r*S/K+(1-r)*S/K)=S := by
  rw [le_div_iff₀ vp]
  constructor
  · intro h
    refine ⟨K*V/J, by positivity, (div_le_one jp).mpr h, div_mul_cancel₀ _ jp.ne', ?_⟩
    intro S hS
    refine ⟨div_nonneg (mul_nonneg (sub_nonneg.mpr ((div_le_one jp).mpr h)) hS) kp.le, ?_⟩
    field_simp
    ring
  · rintro ⟨r,_,hr,eq,_⟩
    rw [← eq]
    exact mul_le_of_le_one_left jp.le hr

-- L10. A strict cold branch forces the same dual cubic to be negative.
theorem cold (a b A B : ℝ) (ha : 0<a) (hb : 0<b) (hn : B<0)
    (hp : 0<A+B*(b-1))
    (bal : 1+2*A*(b-1)+B*(b-1)^2=2*(b-a)*(A+B*(b-1))) :
    1-2*A+B<0 := by
  linarith [mul_pos ha hp, mul_neg_of_neg_of_pos hn (sq_pos_of_pos hb)]

-- L11. Uniform margin in a family with center map b bounded away from zero.
theorem uniformCap (a b b₀ h y : ℝ) (ha : 0<a) (hb : 0<b₀) (hm : b₀≤b)
    (hh : 0<h) (hp : 0<h-h*(b-1))
    (bal : 1+2*h*(b-1)-h*(b-1)^2=2*(b-a)*(h-h*(b-1)))
    (hy : 0<y) (vec : 0<(1-3*h)*y^2+4*h*y-h) :
    1 < h*(3-b₀^2) ∧ 1/4 < y ∧ y*b₀^2 < 4 := by
  have gap : h*b₀^2 < 3*h-1 := by
    have sq : b₀^2 ≤ b^2 := by gcongr
    linarith [mul_le_mul_of_nonneg_left sq hh.le, mul_pos ha hp]
  have neg : 0<3*h-1 := lt_trans (by positivity) gap
  refine ⟨by linarith, ?_, ?_⟩
  · apply lt_of_mul_lt_mul_left _ hh.le
    linarith [mul_pos neg (sq_pos_of_pos hy)]
  · apply lt_of_mul_lt_mul_left _ (mul_pos hh hy).le
    linarith [mul_lt_mul_of_pos_right gap (sq_pos_of_pos hy)]

-- L12. Allow finite residual gradient in the angular coefficient.
theorem surface (f d P W : ℝ) (hd : 0<d) (hf : f<1/3)
    (margin : |P| < (1-3*f)*d) (law : 4*W=(1-3*f)*d-P) :
    0<W ∧ 0<(1-3*f)*d := by
  constructor
  · linarith [le_abs_self P]
  · exact mul_pos (by linarith) hd

-- L13. A finite tolerance version of LAW-0238/early/Early.lean.
theorem radiation (N R K G : ℝ) (hN : 0 < N) (hR : 0 ≤ R)
    (hK : |K - (2*N+3*R)| ≤ N/30)
    (hG : |G - (-2*N/15-R/5)| ≤ N/30) :
    0<K ∧ G/K < -1/30 := by
  have lk := (abs_le.mp hK).1
  have uk := (abs_le.mp hK).2
  have ug := (abs_le.mp hG).2
  have p : 0<K := by linarith
  exact ⟨p,(div_lt_iff₀ p).2 (by linarith)⟩

#print axioms gravityBudget
#print axioms locality
#print axioms axes
#print axioms gapFailure
#print axioms photon
#print axioms multiplicity
#print axioms age
#print axioms fluxSet
#print axioms pulseCapacity
#print axioms cold
#print axioms uniformCap
#print axioms surface
#print axioms radiation
end Late
