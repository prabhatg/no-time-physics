import Mathlib.LinearAlgebra.StdBasis
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Minmax
variable {K : Type*} [Field K] {k : ℕ}

-- A finite family of fewer than k linear forms cannot see every direction.
theorem kernel {ι : Type*} [Fintype ι]
    (L : (Fin k → K) →ₗ[K] (ι → K)) (small : Fintype.card ι < k) :
    ∃ x, x ≠ 0 ∧ L x = 0 := by
  classical
  by_contra no
  have ker : LinearMap.ker L = ⊥ := by
    apply eq_bot_iff.mpr
    intro x hx
    rw [Submodule.mem_bot]
    by_contra h
    exact no ⟨x, h, hx⟩
  let u := L ∘ (Pi.basisFun K (Fin k))
  let v := ⇑(Pi.basisFun K ι)
  have li : LinearIndependent K u := (Pi.basisFun K (Fin k)).linearIndependent.map' L ker
  have spans : Submodule.span K (Set.range v) = ⊤ := (Pi.basisFun K ι).span_eq
  have sub : Set.range u ⊆ (Submodule.span K (Set.range v) : Set (ι → K)) := by
    rw [spans]
    exact fun _ _ => Submodule.mem_top
  obtain ⟨fin, c⟩ := exists_finite_card_le_of_finite_of_linearIndependent_of_span
    (Set.finite_range v) li.linearIndepOn_id sub
  have h₁ : fin.toFinset = Finset.univ.image u := by ext; simp
  have h₂ : (Set.finite_range v).toFinset = Finset.univ.image v := by ext; simp
  rw [h₁, h₂, Finset.card_image_of_injective _ li.injective, Finset.card_univ,
      Fintype.card_fin] at c
  exact (Nat.not_le.mpr small) (le_trans c (by
    simpa only [Finset.card_univ] using (Finset.card_image_le (f:=v) (s:=Finset.univ))))

-- Even the eigenvalue ordering is unnecessary. Coordinates of a k-dimensional
-- Rayleigh subspace are specified by an injective linear map in an eigenbasis.
theorem eigenCount {ι : Type*} [Fintype ι]
    (E : (Fin k → K) →ₗ[K] (ι → K)) (inj : Function.Injective E)
    (w : K → ℝ) (wz : w 0 = 0) (wp : ∀ a, a ≠ 0 → 0 < w a)
    (d : ι → ℝ) (t : ℝ)
    (high : ∀ x, t * (∑ i, w (E x i)) ≤ ∑ i, d i * w (E x i)) :
    k ≤ Fintype.card {i // t ≤ d i} := by
  classical
  by_contra h
  let L := (LinearMap.funLeft K K (Subtype.val : {i // t ≤ d i} → ι)).comp E
  obtain ⟨x, nx, z⟩ := kernel L (lt_of_not_ge h)
  have van (i : ι) (p : t ≤ d i) : E x i = 0 :=
    congrFun z ⟨i,p⟩
  have alive : ∃ i, E x i ≠ 0 := by
    by_contra n
    apply nx
    apply inj
    rw [map_zero]
    funext i
    exact Classical.byContradiction (fun hh => n ⟨i,hh⟩)
  have below (i : ι) (p : E x i ≠ 0) : d i * w (E x i) < t * w (E x i) :=
    mul_lt_mul_of_pos_right (lt_of_not_ge (fun a => p (van i a))) (wp _ p)
  have H := high x
  rw [Finset.mul_sum] at H
  apply (not_lt_of_ge H)
  apply Finset.sum_lt_sum
  · intro i _
    by_cases e : E x i = 0
    · simp [e,wz]
    exact (below i e).le
  · obtain ⟨i,p⟩ := alive
    exact ⟨i,Finset.mem_univ _,below i p⟩

-- In resolvent coordinates, p is the original squared norm on ker A.
-- d are the eigenvalues of (t+A+zB)^(-1/2) B (t+A+zB)^(-1/2).
-- The transformed norm identity and compressed lower form bound are hypotheses.
theorem traceResolvent {ι : Type*} [Fintype ι]
    (E : (Fin k → K) →ₗ[K] (ι → K)) (inj : Function.Injective E)
    (w : K → ℝ) (wz : w 0 = 0) (wp : ∀ a, a ≠ 0 → 0 < w a)
    (d : ι → ℝ) (pos : ∀ i, 0 ≤ d i)
    (t z m : ℝ) (ht : 0 < t) (hz : 0 ≤ z) (hm : 0 ≤ m)
    (p : (Fin k → K) → ℝ)
    (norm : ∀ x, (∑ i, w (E x i)) = t * p x + z * (∑ i, d i * w (E x i)))
    (floor : ∀ x, m * p x ≤ ∑ i, d i * w (E x i)) :
    (k : ℝ) * (m / (t + z*m))^3 ≤ ∑ i, (d i)^3 := by
  classical
  have denom : 0 < t + z*m := add_pos_of_pos_of_nonneg ht (mul_nonneg hz hm)
  let a := m / (t + z*m)
  have ha : 0 ≤ a := div_nonneg hm denom.le
  have high : ∀ x, a * (∑ i, w (E x i)) ≤ ∑ i, d i * w (E x i) := by
    intro x
    unfold a
    rw [div_mul_eq_mul_div, div_le_iff₀ denom, norm]
    linarith only [mul_le_mul_of_nonneg_left (floor x) ht.le]
  have c := eigenCount E inj w wz wp d a high
  rw [Fintype.card_subtype] at c
  let S := Finset.univ.filter (fun i => a ≤ d i)
  have nc : (k : ℝ) ≤ S.card := Nat.cast_le.mpr c
  calc
    _ ≤ (S.card : ℝ) * a^3 := mul_le_mul_of_nonneg_right nc (pow_nonneg ha _)
    _ = ∑ _i ∈ S, a^3 := by rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ S, (d i)^3 := by
      apply Finset.sum_le_sum
      intro i hi
      exact pow_le_pow_left₀ ha (Finset.mem_filter.mp hi).2 _
    _ ≤ ∑ i, (d i)^3 := Finset.sum_le_sum_of_subset_of_nonneg
      (Finset.subset_univ _) (fun i _ _ => pow_nonneg (pos i) _)

end Minmax
#print axioms Minmax.kernel
#print axioms Minmax.eigenCount
#print axioms Minmax.traceResolvent
