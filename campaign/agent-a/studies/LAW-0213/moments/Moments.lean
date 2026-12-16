import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open MeasureTheory
noncomputable section
namespace Spectral

variable {X : Type} [MetricSpace X]

-- A metric-space analogue of interpolation on n+1 distinct points.
theorem nullDirection [Infinite X] {n : ℕ} (L : C(X, ℝ) →ₗ[ℝ] (Fin n → ℝ)) :
    ∃ h, h ≠ 0 ∧ L h = 0 := by
  let p : Fin (n+1) → X := fun i => Infinite.natEmbedding X i.val
  have hp : Function.Injective p := fun _ _ h => Fin.ext ((Infinite.natEmbedding X).injective h)
  let b (i : Fin (n+1)) : C(X, ℝ) :=
    ⟨fun x => ∏ j ∈ Finset.univ.erase i, dist x (p j),
      continuous_finset_prod _ (fun j _ => continuous_id.dist continuous_const)⟩
  have diag (i : Fin (n+1)) : b i (p i) ≠ 0 := by
    change (∏ j ∈ Finset.univ.erase i, dist (p i) (p j)) ≠ 0
    apply Finset.prod_ne_zero_iff.mpr
    intro j hj
    exact dist_ne_zero.mpr (fun he => (Finset.mem_erase.mp hj).1 (hp he.symm))
  have off (i j : Fin (n+1)) (hi : i ≠ j) : b j (p i) = 0 :=
    Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hi, Finset.mem_univ _⟩)
      (show dist (p i) (p i) = 0 from dist_self _)
  let H : (Fin (n+1) → ℝ) →ₗ[ℝ] C(X, ℝ) :=
    { toFun := fun v => ∑ i, (v i) • b i
      map_add' := by intros; simp [add_smul, Finset.sum_add_distrib]
      map_smul' := by intros; simp [Finset.smul_sum, mul_smul] }
  have inject : Function.Injective H := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro v hv
    funext i
    have eq : (∑ j, v j • b j) (p i) = 0 := congrArg (fun u : C(X, ℝ) => u (p i)) hv
    rw [ContinuousMap.sum_apply, Finset.sum_eq_single i] at eq
    · exact (mul_eq_zero.mp eq).resolve_right (diag i)
    · intro j _ hji
      simp [off i j (Ne.symm hji)]
    · simp
  by_contra hn
  have li : Function.Injective L := by
    rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
    intro h he
    by_contra hne
    exact hn ⟨h, hne, he⟩
  have hi : Function.Injective (L.comp H) := li.comp inject
  have impossible := LinearMap.finrank_le_finrank_of_injective hi
  simp at impossible

variable [CompactSpace X]
-- Strict positivity is open even relative to an arbitrary positive starting density.
theorem step [Nonempty X] (f h : C(X, ℝ)) (hf : ∀ x, 0 < f x) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ x, 0 < (f + ε • h) x := by
  obtain ⟨y, _, hy⟩ := isCompact_univ.exists_isMinOn Set.univ_nonempty f.continuous.continuousOn
  let ε := f y / (‖h‖+1)
  have he : 0 < ε := div_pos (hf y) (by positivity)
  refine ⟨ε, he, fun x => ?_⟩
  have bd : -‖h‖ ≤ h x := (abs_le.mp (show |h x| ≤ ‖h‖ by simpa using h.norm_coe_le_norm x)).1
  have eq := div_mul_cancel₀ (f y) (show ‖h‖ + 1 ≠ 0 by positivity)
  change ε * (‖h‖ + 1) = f y at eq
  have lo : f y ≤ f x := hy (Set.mem_univ x)
  change 0 < f x + ε * h x
  nlinarith

variable [MeasurableSpace X] [OpensMeasurableSpace X] (μ : Measure X)
  [IsFiniteMeasure μ]

theorem integr (f h : C(X, ℝ)) : Integrable (fun x => f x * h x) μ :=
  (f.continuous.mul h.continuous).integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

def moment : C(X, ℝ) →ₗ[ℝ] C(X, ℝ) →ₗ[ℝ] ℝ where
  toFun f :=
    { toFun := fun h => ∫ x, f x * h x ∂μ
      map_add' := by
        intro g h
        simp only [ContinuousMap.add_apply, mul_add]
        exact integral_add (integr μ f g) (integr μ f h)
      map_smul' := by
        intro c h
        simp only [ContinuousMap.smul_apply, smul_eq_mul, RingHom.id_apply]
        simp_rw [mul_left_comm (f _) c]
        exact integral_const_mul c _ }
  map_add' := by
    intro f g
    apply LinearMap.ext
    intro h
    change (∫ x, (f x + g x) * h x ∂μ) = _ + _
    simp_rw [add_mul]
    exact integral_add (integr μ f h) (integr μ g h)
  map_smul' := by
    intro c f
    apply LinearMap.ext
    intro h
    change (∫ x, (c * f x) * h x ∂μ) = c * ∫ x, f x * h x ∂μ
    simp_rw [mul_assoc]
    exact integral_const_mul c _

def spectrum (f : C(X, ℝ)) := μ.withDensity (fun x => ENNReal.ofReal (f x))

theorem read (k f : C(X, ℝ)) (hf : ∀ x, 0 < f x) :
    (∫ x, k x ∂spectrum μ f) = moment μ k f := by
  unfold spectrum
  rw [integral_withDensity_eq_integral_toReal_smul (f.continuous.measurable.ennreal_ofReal)]
  change (∫ x, _ ∂μ) = ∫ x, k x * f x ∂μ
  congr 1
  funext x
  rw [ENNReal.toReal_ofReal (hf x).le, smul_eq_mul, mul_comm]
  exact Filter.Eventually.of_forall (fun _ => ENNReal.ofReal_lt_top)

variable [μ.IsOpenPosMeasure]

theorem faithful : Function.Injective (moment μ) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro h he
  apply ContinuousMap.ext
  intro x
  by_contra hx
  have hp : 0 < moment μ h h :=
    integral_pos_of_integrable_nonneg_nonzero (h.continuous.mul h.continuous)
      (integr μ h h) (fun a => mul_self_nonneg _) (mul_ne_zero hx hx)
  rw [he] at hp
  exact lt_irrefl (0 : ℝ) hp

-- Local identifiability on the positive cone is exactly linear representability.
theorem determined [Nonempty X] {n : ℕ} (K : Fin n → C(X, ℝ)) (t f : C(X, ℝ))
    (hf : ∀ x, 0 < f x) :
    (∀ g : C(X, ℝ), (∀ x, 0 < g x) →
      (∀ i, (∫ x, K i x ∂spectrum μ g) = ∫ x, K i x ∂spectrum μ f) →
      (∫ x, t x ∂spectrum μ g) = ∫ x, t x ∂spectrum μ f) ↔
        t ∈ Submodule.span ℝ (Set.range K) := by
  let L := (moment μ) ∘ K
  constructor
  · intro iden
    have contain : (⨅ i, LinearMap.ker (L i)) ≤ LinearMap.ker (moment μ t) := by
      intro h hh
      have h0 : ∀ i, moment μ (K i) h = 0 := (Submodule.mem_iInf _).mp hh
      obtain ⟨ε,he,hpos⟩ := step f h hf
      have ht := iden (f + ε • h) hpos (fun i => by
        rw [read μ _ _ hpos, read μ _ _ hf, map_add, map_smul, h0, smul_zero, add_zero])
      rw [read μ _ _ hpos, read μ _ _ hf, map_add, map_smul, smul_eq_mul] at ht
      exact (mul_eq_zero.mp (add_eq_left.mp ht)).resolve_left he.ne'
    have dual := mem_span_of_iInf_ker_le_ker contain
    change moment μ t ∈ Submodule.span ℝ (Set.range ((moment μ) ∘ K)) at dual
    rw [Set.range_comp, ← Submodule.map_span, Submodule.mem_map] at dual
    obtain ⟨y, hy, he⟩ := dual
    exact faithful μ he ▸ hy
  · intro mem g hg equal
    rw [read μ _ _ hg, read μ _ _ hf]
    induction mem using Submodule.span_induction with
    | mem k h =>
      obtain ⟨i,rfl⟩ := h
      simpa only [read μ _ _ hg, read μ _ _ hf] using equal i
    | zero => simp
    | add a b _ _ ha hb => simp only [map_add, LinearMap.add_apply, ha, hb]
    | smul r a _ ha => simp only [map_smul, LinearMap.smul_apply, ha]

-- Every positive starting spectrum has an indistinguishable rival.
theorem rival [Infinite X] {n : ℕ} (K : Fin n → C(X, ℝ)) (f : C(X, ℝ))
    (hf : ∀ x, 0 < f x) :
    ∃ g : C(X, ℝ), (∀ x, 0 < g x) ∧ spectrum μ g ≠ spectrum μ f ∧
      (∀ i, (∫ x, K i x ∂spectrum μ g) = ∫ x, K i x ∂spectrum μ f) ∧
      ∃ t : C(X, ℝ), (∫ x, t x ∂spectrum μ f) < ∫ x, t x ∂spectrum μ g := by
  let L : C(X, ℝ) →ₗ[ℝ] (Fin n → ℝ) := LinearMap.pi (fun i => moment μ (K i))
  obtain ⟨h,hne,hL⟩ := nullDirection L
  have h0 : ∀ i, moment μ (K i) h = 0 := fun i => congrFun hL i
  obtain ⟨ε,he,hpos⟩ := step f h hf
  obtain ⟨x,hx⟩ := not_forall.mp (mt ContinuousMap.ext hne)
  have hp : 0 < moment μ h h :=
    integral_pos_of_integrable_nonneg_nonzero (h.continuous.mul h.continuous)
      (integr μ h h) (fun a => mul_self_nonneg _) (mul_ne_zero hx hx)
  have test : (∫ x, h x ∂spectrum μ f) < ∫ x, h x ∂spectrum μ (f+ε • h) := by
    rw [read μ _ _ hf, read μ _ _ hpos, map_add, map_smul, smul_eq_mul]
    exact lt_add_of_pos_right _ (mul_pos he hp)
  refine ⟨f+ε • h, hpos, fun eq => ?_, fun i => ?_, h, test⟩
  · rw [eq] at test
    exact lt_irrefl _ test
  · rw [read μ _ _ hpos, read μ _ _ hf, map_add, map_smul, h0, smul_zero, add_zero]

omit [μ.IsOpenPosMeasure] in
theorem finiteSpectrum (f : C(X, ℝ)) : IsFiniteMeasure (spectrum μ f) := by
  have fi : Integrable f μ :=
    f.continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  exact isFiniteMeasure_withDensity fi.lintegral_lt_top.ne

theorem massMatched [Infinite X] {n : ℕ} (K : Fin n → C(X, ℝ)) (f : C(X, ℝ))
    (hf : ∀ x, 0 < f x) :
    ∃ g : C(X, ℝ), (∀ x, 0 < g x) ∧ spectrum μ g ≠ spectrum μ f ∧
      spectrum μ g Set.univ = spectrum μ f Set.univ ∧
      (∀ i, (∫ x, K i x ∂spectrum μ g) = ∫ x, K i x ∂spectrum μ f) := by
  let plus : Fin (n+1) → C(X, ℝ) := Fin.cons 1 K
  obtain ⟨g,hg,hne,equal,_⟩ := rival μ plus f hf
  refine ⟨g,hg,hne,?_,fun i => ?_⟩
  · haveI := finiteSpectrum μ f
    haveI := finiteSpectrum μ g
    have h := equal 0
    simp [plus, integral_const, Measure.real_def] at h
    exact (ENNReal.toReal_eq_toReal (measure_ne_top _ _) (measure_ne_top _ _)).mp h
  · simpa [plus] using equal i.succ

theorem probability [Infinite X] [IsProbabilityMeasure μ] {n : ℕ}
    (K : Fin n → C(X, ℝ)) :
    ∃ ν : Measure X, IsProbabilityMeasure ν ∧ ν ≠ μ ∧
      ∀ i, (∫ x, K i x ∂ν) = ∫ x, K i x ∂μ := by
  obtain ⟨g,_,hne,hMass,hMom⟩ := massMatched μ K 1 (by simp)
  have h : spectrum μ 1 = μ := by simp [spectrum]
  rw [h] at hne hMass hMom
  exact ⟨_, ⟨hMass.trans (measure_univ)⟩, hne, hMom⟩

-- Compactify any high-mass tail by u=1/(1+t), reweight dμ=(1+t)dS.
-- 1 and bounded wave readings become tests vanishing at u=0; t becomes 1-u.
theorem tail [Nonempty X] {n : ℕ} (K : Fin n → C(X, ℝ)) (t f : C(X, ℝ))
    (z : X) (hk : ∀ i, K i z = 0) (ht : t z ≠ 0)
    (hf : ∀ x, 0 < f x) (hu : ∀ x, f x < 1) :
    ∃ g : C(X, ℝ), (∀ x, 0 < g x ∧ g x < 1) ∧
      (∀ i, (∫ x, K i x ∂spectrum μ g) = ∫ x, K i x ∂spectrum μ f) ∧
      (∫ x, t x ∂spectrum μ g) ≠ ∫ x, t x ∂spectrum μ f := by
  have nonspan : t ∉ Submodule.span ℝ (Set.range K) := by
    intro h
    obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun ℝ).mp h
    apply ht
    rw [← hc, ContinuousMap.sum_apply]
    simp [hk]
  have failure := mt (determined μ K t f hf).mp nonspan
  simp only [not_forall, exists_prop] at failure
  obtain ⟨w,hw,hEq,hTest⟩ := failure
  let h := w - f
  have base : ∀ x : X, 0 < (1 - f) x := fun x => sub_pos.mpr (hu x)
  obtain ⟨ε,he,hpos⟩ := step f h hf
  obtain ⟨δ,hd,hcap⟩ := step (1 - f) (-h) base
  let a := min ε δ
  have ha : 0 < a := lt_min he hd
  have he' : a ≤ ε := min_le_left _ _
  have hd' : a ≤ δ := min_le_right _ _
  have inside (x : X) : 0 < (f + a • h) x ∧ (f + a • h) x < 1 := by
    have p : 0 < f x + ε * h x := hpos x
    have q : 0 < 1 - f x + δ * (-h x) := hcap x
    change 0 < f x + a * h x ∧ f x + a * h x < 1
    rcases le_total 0 (h x) with hx | hx
    · constructor <;> nlinarith [hf x]
    · constructor <;> nlinarith [hu x]
  have pos (x : X) := (inside x).1
  refine ⟨_,inside,fun i => ?_,?_⟩
  · have hi := hEq i
    rw [read μ _ _ hw, read μ _ _ hf] at hi
    rw [read μ _ _ pos, read μ _ _ hf, map_add, map_smul, map_sub, hi]
    simp
  · rw [read μ _ _ hw, read μ _ _ hf] at hTest
    rw [read μ _ _ pos, read μ _ _ hf, map_add, map_smul, map_sub,
      smul_eq_mul, ne_eq, add_eq_left]
    exact mul_ne_zero ha.ne' (sub_ne_zero.mpr hTest)

#print axioms nullDirection
#print axioms determined
#print axioms rival
#print axioms massMatched
#print axioms probability
#print axioms tail
end Spectral
