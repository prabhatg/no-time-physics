import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

open MeasureTheory
noncomputable section
namespace FilterLP

variable {α : Type*} [MeasurableSpace α] (μ : Measure α) (r c : α → ℝ)
variable (B Z : ℝ)

def gain (u v : ℝ) (x : α) := u + v * r x - c x
def selector (u v : ℝ) (x : α) : ℝ := if 0 < gain r c u v x then 1 else 0
def cap (u v : ℝ) (x : α) := max (gain r c u v x) 0
def objective (f : α → ℝ) := ∫ x, f x * c x ∂μ

structure Domain (f : α → ℝ) : Prop where
  box : ∀ᵐ x ∂μ, 0 ≤ f x ∧ f x ≤ 1
  mass : Integrable f μ
  charge : Integrable (fun x => f x * r x) μ
  cost : Integrable (fun x => f x * c x) μ

structure Feasible (f : α → ℝ) : Prop extends Domain μ r c f where
  norm : ∫ x, f x ∂μ = B
  matchR : ∫ x, f x * r x ∂μ = Z

def dual (u v : ℝ) := u*B + v*Z - ∫ x, cap r c u v x ∂μ

def primalSet : Set ℝ := {z | ∃ f, Feasible μ r c B Z f ∧ z = objective μ c f}
def dualSet : Set ℝ := {z | ∃ u v, Integrable (cap r c u v) μ ∧ z = dual μ r c B Z u v}

variable {μ r c B Z}
omit [MeasurableSpace α] in
theorem saturation (r c : α → ℝ) (u v : ℝ) (x : α) :
    selector r c u v x * gain r c u v x = cap r c u v x := by
  unfold selector cap
  split
  · next h => rw [max_eq_left h.le, one_mul]
  · next h => rw [max_eq_right (le_of_not_gt h), zero_mul]

theorem product {f : α → ℝ} (h : Domain μ r c f) (u v : ℝ) :
    Integrable (fun x => f x * gain r c u v x) μ := by
  have a := ((h.mass.const_mul u).add (h.charge.const_mul v)).sub h.cost
  refine a.congr (Filter.Eventually.of_forall ?_)
  intro x
  change u * f x + v * (f x * r x) - f x * c x = f x * (u + v * r x - c x)
  ring

theorem costGain {f : α → ℝ} (h : Feasible μ r c B Z f) (u v : ℝ) :
    (∫ x, f x * gain r c u v x ∂μ) = u*B + v*Z - objective μ c f := by
  have a : (fun x => f x * gain r c u v x) =
      (fun x => (u*f x + v*(f x*r x)) - f x*c x) := by
    funext x
    unfold gain
    ring
  have i : Integrable (fun x => u*f x + v*(f x*r x)) μ := (h.mass.const_mul u).add (h.charge.const_mul v)
  rw [a, integral_sub i h.cost,
      integral_add (h.mass.const_mul u) (h.charge.const_mul v), integral_const_mul,
      integral_const_mul, h.norm, h.matchR]
  rfl

theorem domin {f : α → ℝ} (h : Domain μ r c f) (u v : ℝ) :
    ∀ᵐ x ∂μ, f x * gain r c u v x ≤ cap r c u v x := by
  filter_upwards [h.box] with x hx
  unfold cap
  rcases le_total 0 (gain r c u v x) with a|a
  · rw [max_eq_left a]
    exact mul_le_of_le_one_left a hx.2
  · rw [max_eq_right a]
    exact mul_nonpos_of_nonneg_of_nonpos hx.1 a

theorem weak {f : α → ℝ} (h : Feasible μ r c B Z f) {u v : ℝ}
    (i : Integrable (cap r c u v) μ) : dual μ r c B Z u v ≤ objective μ c f := by
  have a := integral_mono_ae (product h.toDomain u v) i (domin h.toDomain u v)
  rw [costGain h] at a
  unfold dual
  linarith

theorem attain {u v : ℝ} (h : Feasible μ r c B Z (selector r c u v)) :
    Integrable (cap r c u v) μ ∧
    dual μ r c B Z u v = objective μ c (selector r c u v) := by
  have e : (fun x => selector r c u v x * gain r c u v x) = cap r c u v :=
    funext (saturation r c u v)
  constructor
  · rw [← e]
    exact product h.toDomain u v
  · unfold dual
    rw [← e, costGain h]
    ring

theorem strong {u v : ℝ} (h : Feasible μ r c B Z (selector r c u v)) :
    IsLeast (primalSet μ r c B Z) (dual μ r c B Z u v) ∧
    IsGreatest (dualSet μ r c B Z) (dual μ r c B Z u v) ∧
    sInf (primalSet μ r c B Z) = sSup (dualSet μ r c B Z) := by
  obtain ⟨i,e⟩ := attain h
  have least : IsLeast (primalSet μ r c B Z) (dual μ r c B Z u v) := by
    refine ⟨⟨_,h,e⟩,?_⟩
    rintro _ ⟨f,hf,rfl⟩
    exact weak hf i
  have greatest : IsGreatest (dualSet μ r c B Z) (dual μ r c B Z u v) := by
    refine ⟨⟨u,v,i,rfl⟩,?_⟩
    rintro _ ⟨a,b,hi,rfl⟩
    rw [e]
    exact weak h hi
  exact ⟨least, greatest, least.csInf_eq.trans greatest.csSup_eq.symm⟩

theorem unique {f : α → ℝ} (hf : Feasible μ r c B Z f) {u v : ℝ}
    (hs : Feasible μ r c B Z (selector r c u v))
    (e : objective μ c f = sInf (primalSet μ r c B Z))
    (noTie : ∀ᵐ x ∂μ, gain r c u v x ≠ 0) : f =ᵐ[μ] selector r c u v := by
  have i := (attain hs).1
  have eq := e.trans (strong hs).1.csInf_eq
  unfold dual at eq
  have ii := product hf.toDomain u v
  have zero : (∫ x, cap r c u v x - f x * gain r c u v x ∂μ) = 0 := by
    rw [integral_sub i ii, costGain hf]
    linarith
  have nonneg : 0 ≤ᵐ[μ] (fun x => cap r c u v x - f x * gain r c u v x) := by
    filter_upwards [domin hf.toDomain u v] with x hx
    exact sub_nonneg.mpr hx
  have z := (integral_eq_zero_iff_of_nonneg_ae nonneg (i.sub ii)).mp zero
  filter_upwards [z, noTie] with x hx he
  change cap r c u v x - f x * gain r c u v x = 0 at hx
  apply mul_right_cancel₀ he
  rw [saturation]
  exact (sub_eq_zero.mp hx).symm

theorem bracket {l h : ℝ} (uv : ℝ → ℝ) (ord : l ≤ h)
    (dom : ∀ v ∈ Set.Icc l h, Domain μ r c (selector r c (uv v) v))
    (mass : ∀ v ∈ Set.Icc l h, (∫ x, selector r c (uv v) v x ∂μ) = B)
    (cont : ContinuousOn (fun v => ∫ x, selector r c (uv v) v x * r x ∂μ) (Set.Icc l h))
    (lo : (∫ x, selector r c (uv l) l x * r x ∂μ) ≤ Z)
    (hi : Z ≤ ∫ x, selector r c (uv h) h x * r x ∂μ) :
    ∃ v ∈ Set.Icc l h, Feasible μ r c B Z (selector r c (uv v) v) ∧
      sInf (primalSet μ r c B Z) = sSup (dualSet μ r c B Z) := by
  obtain ⟨v,hv,e⟩ := intermediate_value_Icc ord cont (show Z ∈ _ from ⟨lo,hi⟩)
  have f : Feasible μ r c B Z (selector r c (uv v) v) := ⟨dom v hv,mass v hv,e⟩
  exact ⟨v,hv,f,(strong f).2.2⟩


open Filter Topology

theorem selectorContinuous {weight : α → ℝ} {I : Set ℝ} {u : ℝ → ℝ}
    (cu : ContinuousOn u I)
    (meas : ∀ v ∈ I, Integrable (fun x => selector r c (u v) v x * weight x) μ)
    (noTie : ∀ v ∈ I, ∀ᵐ x ∂μ, gain r c (u v) v x ≠ 0)
    (envelope : α → ℝ) (he : Integrable envelope μ)
    (bound : ∀ v ∈ I, ∀ᵐ x ∂μ, ‖selector r c (u v) v x * weight x‖ ≤ envelope x) :
    ContinuousOn (fun v => ∫ x, selector r c (u v) v x * weight x ∂μ) I := by
  intro v hv
  have hvI : ∀ᶠ w in 𝓝[I] v, w ∈ I := self_mem_nhdsWithin
  refine tendsto_integral_filter_of_dominated_convergence
    (F := fun w x => selector r c (u w) w x * weight x)
    (f := fun x => selector r c (u v) v x * weight x)
    envelope ?_ ?_ he ?_
  · exact hvI.mono (fun w hw => (meas w hw).aestronglyMeasurable)
  · exact hvI.mono (fun w hw => bound w hw)
  filter_upwards [noTie v hv] with x hx
  have tend : Tendsto (fun w => gain r c (u w) w x)
      (𝓝[I] v) (𝓝 (gain r c (u v) v x)) := by
    have hu : Tendsto u (𝓝[I] v) (𝓝 (u v)) := cu v hv
    have hi : Tendsto (fun w => w) (𝓝[I] v) (𝓝 v) := continuousWithinAt_id
    exact (hu.add (hi.mul tendsto_const_nhds)).sub tendsto_const_nhds
  apply tendsto_const_nhds.congr'
  rcases lt_or_gt_of_ne hx with hn|hp
  · filter_upwards [tend.eventually (gt_mem_nhds hn)] with w hw
    simp only [selector, if_neg (not_lt_of_gt hn),if_neg (not_lt_of_gt hw)]
  · filter_upwards [tend.eventually (lt_mem_nhds hp)] with w hw
    simp only [selector, if_pos hp, if_pos hw]

-- A scalar normalization on the second multiplier, with no differentiability.
theorem calibrate {I : Set ℝ} {M : ℝ → ℝ → ℝ}
    (moving : ∀ z, ContinuousOn (fun v => M v z) I)
    (strict : ∀ v ∈ I, StrictMono (M v))
    (edge : ∀ v ∈ I, ∃ a b, a ≤ b ∧ ContinuousOn (M v) (Set.Icc a b) ∧
      M v a ≤ B ∧ B ≤ M v b) :
    ∃ u : ℝ → ℝ, ContinuousOn u I ∧ ∀ v ∈ I, M v (u v) = B := by
  have chooseM : ∀ v, ∃ z, v ∈ I → M v z = B := by
    intro v
    by_cases hv : v ∈ I
    · obtain ⟨a,b,hab,cont,lo,hi⟩ := edge v hv
      obtain ⟨z,_,eq⟩ := intermediate_value_Icc hab cont (show B ∈ _ from ⟨lo,hi⟩)
      exact ⟨z, fun _ => eq⟩
    · exact ⟨0,fun x => False.elim (hv x)⟩
  choose u eq using chooseM
  refine ⟨u,?_,eq⟩
  intro v hv
  change Tendsto u (𝓝[I] v) (𝓝 (u v))
  rw [tendsto_order]
  have mem : ∀ᶠ w in 𝓝[I] v, w ∈ I := self_mem_nhdsWithin
  constructor
  · intro z hz
    have h : M v z < B := (strict v hv hz).trans_eq (eq v hv)
    have hu : Tendsto (fun w => M w z) (𝓝[I] v) (𝓝 (M v z)) := moving z v hv
    filter_upwards [mem, hu.eventually (gt_mem_nhds h)] with w hw h'
    exact (strict w hw).lt_iff_lt.mp (h'.trans_eq (eq w hw).symm)
  · intro z hz
    have h : B < M v z := (eq v hv).symm.trans_lt (strict v hv hz)
    have hu : Tendsto (fun w => M w z) (𝓝[I] v) (𝓝 (M v z)) := moving z v hv
    filter_upwards [mem, hu.eventually (lt_mem_nhds h)] with w hw h'
    exact (strict w hw).lt_iff_lt.mp ((eq w hw).trans_lt h')

theorem continuum {l h : ℝ} (uv : ℝ → ℝ) (ord : l ≤ h)
    (dom : ∀ v ∈ Set.Icc l h, Domain μ r c (selector r c (uv v) v))
    (mass : ∀ v ∈ Set.Icc l h, (∫ x, selector r c (uv v) v x ∂μ) = B)
    (cu : ContinuousOn uv (Set.Icc l h))
    (noTie : ∀ v ∈ Set.Icc l h, ∀ᵐ x ∂μ, gain r c (uv v) v x ≠ 0)
    (envelope : α → ℝ) (he : Integrable envelope μ)
    (bound : ∀ v ∈ Set.Icc l h, ∀ᵐ x ∂μ,
      ‖selector r c (uv v) v x * r x‖ ≤ envelope x)
    (lo : (∫ x, selector r c (uv l) l x * r x ∂μ) ≤ Z)
    (hi : Z ≤ ∫ x, selector r c (uv h) h x * r x ∂μ) :
    ∃ v ∈ Set.Icc l h, Feasible μ r c B Z (selector r c (uv v) v) ∧
      sInf (primalSet μ r c B Z) = sSup (dualSet μ r c B Z) ∧
      ∀ f, Feasible μ r c B Z f → objective μ c f = sInf (primalSet μ r c B Z) →
        f =ᵐ[μ] selector r c (uv v) v := by
  have cont := selectorContinuous cu (fun v hv => (dom v hv).charge) noTie envelope he bound
  obtain ⟨v,hv,hs,eq⟩ := bracket uv ord dom mass cont lo hi
  exact ⟨v,hv,hs,eq,fun _ hf e => unique hf hs e (noTie v hv)⟩

-- The sign tests need only hold on the two endpoint mass shells.
theorem solve {l h : ℝ} (ord : l ≤ h)
    (moving : ∀ z, ContinuousOn (fun v => ∫ x, selector r c z v x ∂μ) (Set.Icc l h))
    (incr : ∀ v ∈ Set.Icc l h, StrictMono (fun z => ∫ x, selector r c z v x ∂μ))
    (edge : ∀ v ∈ Set.Icc l h, ∃ a b, a ≤ b ∧
      ContinuousOn (fun z => ∫ x, selector r c z v x ∂μ) (Set.Icc a b) ∧
      (∫ x, selector r c a v x ∂μ) ≤ B ∧ B ≤ ∫ x, selector r c b v x ∂μ)
    (dom : ∀ v ∈ Set.Icc l h, ∀ z, (∫ x, selector r c z v x ∂μ) = B →
        Domain μ r c (selector r c z v))
    (noTie : ∀ v ∈ Set.Icc l h, ∀ z, ∀ᵐ x ∂μ, gain r c z v x ≠ 0)
    (envelope : α → ℝ) (he : Integrable envelope μ)
    (bound : ∀ v ∈ Set.Icc l h, ∀ z, (∫ x, selector r c z v x ∂μ) = B →
      ∀ᵐ x ∂μ, ‖selector r c z v x * r x‖ ≤ envelope x)
    (lo : ∀ z, (∫ x, selector r c z l x ∂μ) = B →
        (∫ x, selector r c z l x * r x ∂μ) ≤ Z)
    (hi : ∀ z, (∫ x, selector r c z h x ∂μ) = B →
        Z ≤ ∫ x, selector r c z h x * r x ∂μ) :
    ∃ u v, Feasible μ r c B Z (selector r c u v) ∧
      sInf (primalSet μ r c B Z) = sSup (dualSet μ r c B Z) ∧
      ∀ f, Feasible μ r c B Z f → objective μ c f = sInf (primalSet μ r c B Z) →
        f =ᵐ[μ] selector r c u v := by
  obtain ⟨uv,cu,mass⟩ := calibrate
    (M := fun v z => ∫ x, selector r c z v x ∂μ) moving incr edge
  obtain ⟨v,_,sel,eq,uniq⟩ := continuum uv ord
    (fun v hv => dom v hv _ (mass v hv)) mass cu
    (fun v hv => noTie v hv _) envelope he (fun v hv => bound v hv _ (mass v hv))
    (lo _ (mass l ⟨le_rfl,ord⟩)) (hi _ (mass h ⟨ord,le_rfl⟩))
  exact ⟨uv v,v,sel,eq,uniq⟩

theorem noUniformLower {f : α → ℝ} (i : Integrable f μ)
    (large : ¬ IsFiniteMeasure μ) {δ : ℝ} (h : 0 < δ) :
    ¬ (∀ᵐ x ∂μ, δ ≤ f x) := by
  intro hyp
  have m : Integrable (fun _ : α => δ) μ := by
    apply i.mono' aestronglyMeasurable_const
    simpa [Real.norm_of_nonneg h.le] using hyp
  exact large ((integrable_const_iff_isFiniteMeasure h.ne').mp m)


def mix (p q e : ℝ) (f g k : α → ℝ) : α → ℝ := fun x => p*f x + q*g x + e*k x

theorem mixInt {p q e : ℝ} {f g k : α → ℝ}
    (h : Integrable f μ) (i : Integrable g μ) (j : Integrable k μ) :
    Integrable (mix p q e f g k) μ ∧
    (∫ x, mix p q e f g k x ∂μ) = p*(∫ x, f x ∂μ) + q*(∫ x, g x ∂μ) +
      e*(∫ x, k x ∂μ) := by
  have a : Integrable (fun x => p*f x+q*g x) μ :=
    (h.const_mul p).add (i.const_mul q)
  refine ⟨a.add (j.const_mul e),?_⟩
  unfold mix
  rw [integral_add a (j.const_mul e), integral_add (h.const_mul p) (i.const_mul q),
      integral_const_mul, integral_const_mul, integral_const_mul]

theorem mixMul {p q e : ℝ} {f g k : α → ℝ}
    (h : Integrable (fun x => f x*r x) μ) (i : Integrable (fun x => g x*r x) μ)
    (j : Integrable (fun x => k x*r x) μ) :
    Integrable (fun x => mix p q e f g k x * r x) μ ∧
    (∫ x, mix p q e f g k x * r x ∂μ) = p*(∫ x, f x*r x ∂μ) +
      q*(∫ x, g x*r x ∂μ) + e*(∫ x, k x*r x ∂μ) := by
  rw [show (fun x => mix p q e f g k x * r x) = mix p q e (fun x => f x*r x)
    (fun x => g x*r x) (fun x => k x*r x) by funext x; unfold mix; ring]
  exact mixInt h i j

theorem strict {p q e : ℝ} {f g k : α → ℝ}
    (hf : Domain μ r c f) (hg : Domain μ r c g) (hk : Domain μ r c k)
    (pos : ∀ᵐ x ∂μ, 0 < k x)
    (hp : 0 < p) (hq : 0 < q) (he : 0 < e) (capB : p+q+e < 1)
    (m : p*(∫ x, f x ∂μ) + q*(∫ x, g x ∂μ) + e*(∫ x, k x ∂μ) = B)
    (z : p*(∫ x, f x*r x ∂μ) + q*(∫ x, g x*r x ∂μ) + e*(∫ x, k x*r x ∂μ) = Z) :
    Feasible μ r c B Z (mix p q e f g k) ∧ (∀ᵐ x ∂μ, 0 < mix p q e f g k x ∧
       mix p q e f g k x < 1) := by
  have s : ∀ᵐ x ∂μ, 0 < mix p q e f g k x ∧ mix p q e f g k x < 1 := by
    filter_upwards [hf.box,hg.box,hk.box,pos] with x a b d y
    unfold mix
    exact ⟨add_pos_of_nonneg_of_pos
      (add_nonneg (mul_nonneg hp.le a.1) (mul_nonneg hq.le b.1)) (mul_pos he y),
      lt_of_le_of_lt (add_le_add (add_le_add (mul_le_of_le_one_right hp.le a.2)
        (mul_le_of_le_one_right hq.le b.2)) (mul_le_of_le_one_right he.le d.2)) capB⟩
  have norm := mixInt (p:=p) (q:=q) (e:=e) hf.mass hg.mass hk.mass
  have char := mixMul (p:=p) (q:=q) (e:=e) hf.charge hg.charge hk.charge
  refine ⟨⟨⟨?_, norm.1, char.1,(mixMul hf.cost hg.cost hk.cost).1⟩,
      norm.2.trans m,char.2.trans z⟩,s⟩
  filter_upwards [s] with x hx
  exact ⟨hx.1.le,hx.2.le⟩

theorem cramer (u v x y b z : ℝ) (h : u*y-v*x ≠ 0) :
    let p := (b*y-v*z)/(u*y-v*x)
    let q := (u*z-b*x)/(u*y-v*x)
    p*u + q*v = b ∧ p*x + q*y = z := by
  dsimp
  constructor <;> field_simp <;> ring

#print axioms calibrate
#print axioms strong
#print axioms solve
#print axioms continuum
#print axioms unique
#print axioms noUniformLower
#print axioms strict
#print axioms cramer
end FilterLP
