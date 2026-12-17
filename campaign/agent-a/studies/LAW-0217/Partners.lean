import Mathlib.MeasureTheory.Measure.Haar.Unique
open MeasureTheory Set
namespace Partners
variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsFiniteMeasure μ]

theorem wandering (U : ℤ → Set Ω) (m : ∀ i, MeasurableSet (U i))
    (sep : ∀ i j, i ≠ j → Disjoint (U i) (U j))
    (same : ∀ i, μ (U i) = μ (U 0)) : μ (⋃ i, U i) = 0 := by
  have dis : Pairwise (Function.onFun Disjoint U) := fun i j h => sep i j h
  have h := measure_iUnion (μ:=μ) dis m
  have k : (fun i => μ (U i)) = (fun _ : ℤ => μ (U 0)) := funext same
  rw [k] at h
  by_cases p : μ (U 0) = 0
  · exact measure_iUnion_null fun i => (same i).trans p
  · rw [ENNReal.tsum_const_eq_top_of_ne_zero p] at h
    exact False.elim ((measure_ne_top μ _) h)

def topBin (B : Ω → Set ℤ) (i : ℤ) := {x | IsGreatest (B x) i}

theorem maxima (B : Ω → Set ℤ) (m : ∀ i, MeasurableSet (topBin B i))
    (boost : ℤ → Ω → Ω)
    (pres : ∀ i, MeasurePreserving (boost i) μ μ)
    (shift : ∀ i x, B (boost i x) = (fun j => j+i) '' B x) :
    μ (⋃ i, topBin B i) = 0 := by
  apply wandering μ _ m
  · intro i j h
    exact disjoint_left.mpr (fun _ hi hj => h (IsGreatest.unique hi hj))
  intro i
  have e : boost i ⁻¹' topBin B i = topBin B 0 := by
    ext x
    change IsGreatest (B (boost i x)) i ↔ IsGreatest (B x) 0
    rw [shift]
    constructor
    · rintro ⟨⟨j,hj,eq⟩,cap⟩
      change j+i=i at eq
      have : j = 0 := by omega
      refine ⟨this ▸ hj, ?_⟩
      intro a ha
      have u : a+i ≤ i := cap (mem_image_of_mem _ ha)
      omega
    · rintro ⟨hz,cap⟩
      refine ⟨⟨0,hz,zero_add i⟩,?_⟩
      rintro _ ⟨j,hj,rfl⟩
      have u : j ≤ 0 := cap hj
      change j+i ≤ i
      omega
  exact ((pres i).measure_preimage (m i).nullMeasurableSet).symm.trans (congrArg μ e)

omit [IsFiniteMeasure μ] in
theorem dichotomy {X : Type*} (N : Ω → Set X) (a b : Ω → Set ℤ)
    (ha : μ (⋃ i, topBin a i) = 0) (hb : μ (⋃ i, topBin b i) = 0)
    (bins : ∀ x, (N x).Finite → (a x).Finite ∧ (b x).Finite)
    (cover : ∀ x, (N x).Nonempty → (a x).Nonempty ∨ (b x).Nonempty) :
    ∀ᵐ x ∂μ, N x = ∅ ∨ (N x).Infinite := by
  have aux : ∀ (B : Ω → Set ℤ) (x : Ω), (B x).Finite → (B x).Nonempty →
      x ∈ ⋃ i, topBin B i := by
    intro B x fin ne
    have h : fin.toFinset.Nonempty := by simpa using ne
    apply mem_iUnion.mpr
    refine ⟨fin.toFinset.max' h, ?_⟩
    constructor
    · simpa using Finset.max'_mem _ h
    · intro j hj
      exact Finset.le_max' _ _ (by simpa using hj)
  rw [ae_iff]
  apply measure_mono_null _ (measure_union_null ha hb)
  intro x h
  change ¬ (N x = ∅ ∨ (N x).Infinite) at h
  have f := not_not.mp (show ¬ ¬ (N x).Finite from fun k => h (Or.inr k))
  rcases cover x (nonempty_iff_ne_empty.mpr (fun e => h (Or.inl e))) with l|r
  · exact Or.inl (aux a x (bins x f).1 l)
  · exact Or.inr (aux b x (bins x f).2 r)

theorem obstruction (α β : Measure ℝ) [NoAtoms β] (S : Set ℝ)
    (sc : S.Countable) (mass : α S ≠ 0) : α ≠ β := by
  rintro rfl
  exact mass (sc.measure_zero α)
#print axioms maxima
#print axioms dichotomy
#print axioms obstruction
-- G is the free transitive null-rotation / boost group on the punctured chart.
theorem cone {G : Type*} [TopologicalSpace G] [Group G] [IsTopologicalGroup G]
    [MeasurableSpace G] [BorelSpace G] [LocallyCompactSpace G] [SecondCountableTopology G]
    (P D : Measure G) [Measure.IsHaarMeasure D] [IsFiniteMeasureOnCompacts P]
    [Measure.IsMulLeftInvariant P] (W : Set G)
    (lo : D W ≠ 0) (hi : D W ≠ ⊤) :
    ∃! c : ENNReal, P = c • D := by
  have h := Measure.isMulLeftInvariant_eq_smul P D
  let k : ENNReal := ↑(Measure.haarScalarFactor P D)
  have he : P = k • D := by exact h
  refine ⟨k,he,?_⟩
  intro c hc
  have q := congrArg (fun m : Measure G => m W) (hc.symm.trans he)
  simp only [Measure.smul_apply, smul_eq_mul] at q
  exact (ENNReal.mul_left_inj lo hi).mp q
#print axioms cone
end Partners
