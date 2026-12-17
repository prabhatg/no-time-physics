import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.MeasureTheory.Measure.Real
open MeasureTheory Set Filter
open scoped ENNReal symmDiff

namespace Law222
variable {Ω : Type*} [m : MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (A : Set (Set Ω))

theorem slab (u : ℝ) (h : u ≠ 0) (n : ℤ) :
    ⌊Real.log |u * Real.exp (n : ℝ)|⌋ = ⌊Real.log |u|⌋ + n := by
  rw [abs_mul, abs_of_pos (Real.exp_pos _),
    Real.log_mul (abs_ne_zero.mpr h) (Real.exp_pos _).ne', Real.log_exp, Int.floor_add_intCast]

def Approx (s : Set Ω) := ∀ ε : ℝ, 0 < ε → ∃ b ∈ A, μ.real (s ∆ b) < ε

theorem density (gen : m = MeasurableSpace.generateFrom A) (pi : IsPiSystem A)
    (emp : ∅ ∈ A) (comp : ∀ a ∈ A, aᶜ ∈ A)
    (join : ∀ a ∈ A, ∀ b ∈ A, a ∪ b ∈ A)
    (s : Set Ω) (hs : MeasurableSet s) : Approx μ A s := by
  have exactA : ∀ a ∈ A, Approx μ A a := by
    intro a ha ε h
    exact ⟨a,ha,by simpa using h⟩
  refine MeasurableSpace.induction_on_inter (C := fun a _ => Approx μ A a) gen pi
    (exactA _ emp) exactA ?_ ?_ s hs
  · intro a _ ha ε h
    obtain ⟨b,hb,he⟩ := ha ε h
    exact ⟨bᶜ,comp b hb,by rw [compl_symmDiff_compl]; exact he⟩
  intro f _ hm hf ε h
  have acc (n : ℕ) : Approx μ A (Accumulate f n) := by
    induction n with
    | zero => simpa [Accumulate] using hf 0
    | succ n ih =>
      intro d hd
      obtain ⟨a,ha,hea⟩ := ih (d/2) (half_pos hd)
      obtain ⟨b,hb,heb⟩ := hf (n+1) (d/2) (half_pos hd)
      refine ⟨a ∪ b,join _ ha _ hb,?_⟩
      rw [accumulate_succ]
      have sub : (Accumulate f n ∪ f (n+1)) ∆ (a ∪ b) ⊆
          (Accumulate f n ∆ a) ∪ (f (n+1) ∆ b) := by
        intro x
        simp only [Set.mem_symmDiff, Set.mem_union]
        tauto
      exact lt_of_le_of_lt ((measureReal_mono sub).trans (measureReal_union_le (μ := μ) _ _)) (by linarith)
  have tr := tendsto_measure_iUnion_atTop (μ := μ) (s := Accumulate f) monotone_accumulate
  rw [iUnion_accumulate] at tr
  have tr' := (ENNReal.tendsto_toReal (measure_ne_top μ _)).comp tr
  obtain ⟨n,hn⟩ := (tr'.eventually (lt_mem_nhds
    (sub_lt_self (μ.real (⋃ i, f i)) (half_pos h)))).exists
  change μ.real (⋃ i, f i) - ε/2 < μ.real (Accumulate f n) at hn
  obtain ⟨b,hb,he⟩ := acc n (ε/2) (half_pos h)
  refine ⟨b,hb,?_⟩
  have sub : Accumulate f n ⊆ ⋃ i, f i := by
    exact iUnion₂_subset fun i _ => subset_iUnion f i
  have hm' : MeasurableSet (Accumulate f n) := MeasurableSet.iUnion
    fun i => MeasurableSet.iUnion fun _ => hm i
  apply lt_of_le_of_lt (measureReal_symmDiff_le (t := Accumulate f n) b)
  rw [symmDiff_of_ge sub, measureReal_diff sub hm']
  linarith

theorem zeroOne (gen : m = MeasurableSpace.generateFrom A) (pi : IsPiSystem A)
    (emp : ∅ ∈ A) (comp : ∀ a ∈ A, aᶜ ∈ A)
    (join : ∀ a ∈ A, ∀ b ∈ A, a ∪ b ∈ A)
    (E : Set Ω) (he : MeasurableSet E)
    (boost : ∀ b ∈ A, ∃ T : Ω → Ω, MeasurePreserving T μ μ ∧ E =ᵐ[μ] T ⁻¹' E ∧
      μ.real (b ∩ T ⁻¹' b) = μ.real b ^ 2) : μ.real E = 0 ∨ μ.real E = 1 := by
  by_contra! hn
  have h0 : 0 < μ.real E := lt_of_le_of_ne measureReal_nonneg (Ne.symm hn.1)
  have h1 : μ.real E < 1 := lt_of_le_of_ne measureReal_le_one hn.2
  let d := μ.real E * (1 - μ.real E) / 4
  have hd : 0 < d := div_pos (mul_pos h0 (sub_pos.mpr h1)) (by norm_num)
  obtain ⟨b,hb,he'⟩ := density μ A gen pi emp comp join E he d hd
  have bm : MeasurableSet b := by rw [gen]; exact MeasurableSpace.measurableSet_generateFrom hb
  obtain ⟨T,ht,hE,hi⟩ := boost b hb
  have hshift : μ.real (E ∆ (T ⁻¹' b)) = μ.real (E ∆ b) := by
    rw [measureReal_congr (ae_eq_set_symmDiff hE (EventuallyEq.rfl (f := T ⁻¹' b))),
        ← Set.preimage_symmDiff]
    exact ht.measureReal_preimage (he.symmDiff bm).nullMeasurableSet
  have tri := measureReal_symmDiff_le (μ := μ) (s := b) (t := E) (T ⁻¹' b)
  rw [symmDiff_comm b E,hshift] at tri
  have sub : b \ (T ⁻¹' b) ⊆ b ∆ (T ⁻¹' b) := fun _ h => Set.mem_symmDiff.mpr (Or.inl h)
  have close := (measureReal_mono sub).trans tri
  have eq := measureReal_inter_add_diff (μ := μ) (s := b) (ht.measurable bm)
  rw [hi] at eq
  have small : μ.real b - μ.real b ^ 2 < 2*d := by linarith
  have ab := (abs_measureReal_sub_le_measureReal_symmDiff
    (μ := μ) he.nullMeasurableSet bm.nullMeasurableSet).trans_lt he'
  have b0 : 0 ≤ μ.real b := measureReal_nonneg
  have b1 : μ.real b ≤ 1 := measureReal_le_one
  have aux : |1 - μ.real E - μ.real b| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  have bound := mul_le_mul_of_nonneg_left aux (abs_nonneg (μ.real E - μ.real b))
  rw [← abs_mul,mul_one] at bound
  have hh := lt_of_le_of_lt (le_abs_self _) (bound.trans_lt ab)
  unfold d at *
  nlinarith

#print axioms slab
#print axioms density
#print axioms zeroOne
end Law222

namespace Law222
noncomputable def survival (K q : ℝ) := if q ≤ K then (1:ℝ) else (K/q)^4

theorem inversion_balance (K q : ℝ) (hK : 0 < K) (hq : 0 < q) :
    survival K q = survival K (K^2/q) * (K/q)^4 := by
  have he : K^2/q ≤ K ↔ K ≤ q := by
    rw [div_le_iff₀ hq,pow_two,mul_le_mul_left hK]
  unfold survival
  rw [if_congr he rfl rfl]
  rcases lt_trichotomy q K with h|h|h
  · rw [if_pos h.le,if_neg (not_le.mpr h),← mul_pow]
    have hc : K / (K ^ 2 / q) * (K / q) = 1 := by field_simp; ring
    rw [hc,one_pow]
  · subst q
    simp [div_self hK.ne']
  · rw [if_neg (not_le.mpr h),if_pos h.le,one_mul]

theorem orientation (t T x X y Y z Z : ℝ) (ht : 0 < t) (h : t < T)
    (ch : 0 < (T-t)^2-(X-x)^2-(Y-y)^2-(Z-z)^2) :
    0 < t*(T^2-X^2-Y^2-Z^2) - T*(t^2-x^2-y^2-z^2) := by
  have hp := mul_pos (mul_pos ht (ht.trans h)) ch
  apply pos_of_mul_pos_right _ (sub_pos.mpr h).le
  nlinarith only [hp,sq_nonneg (T*x-t*X),sq_nonneg (T*y-t*Y),sq_nonneg (T*z-t*Z)]

#print axioms inversion_balance
#print axioms orientation
end Law222
