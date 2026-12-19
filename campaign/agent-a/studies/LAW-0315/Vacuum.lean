import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.Trace

namespace Vacuum
open Matrix
open scoped Matrix ComplexConjugate
variable {n m : Type*} [Fintype n] [DecidableEq n] [Fintype m] [DecidableEq m]

theorem equalBranch (U ρ : Matrix n n ℂ) (hu : Uᴴ * U = 1) (hρ : ρ.trace = 1) :
    (U * ρ * Uᴴ).trace = 1 := by
  rw [Matrix.trace_mul_cycle, hu, Matrix.one_mul, hρ]

theorem similarity (A U : Matrix n n ℂ) (h : Uᴴ * U = 1) :
    (Uᴴ * A * U).det = A.det := by
  rw [Matrix.det_mul, Matrix.det_mul, mul_right_comm, ← Matrix.det_mul, h, Matrix.det_one, one_mul]

theorem gauge (H : Matrix m n ℂ) (U : Matrix m m ℂ) (V : Matrix n n ℂ)
    (hu : Uᴴ * U = 1) (hv : Vᴴ * V = 1) :
    (1 + (U * H * V)ᴴ * (U * H * V)).det = (1 + Hᴴ * H).det := by
  rw [← similarity (1 + Hᴴ * H) V hv]
  congr 1
  rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_one, hv, Matrix.conjTranspose_mul,
      Matrix.conjTranspose_mul]
  simp only [Matrix.mul_assoc]
  rw [← Matrix.mul_assoc Uᴴ U,hu,Matrix.one_mul]

set_option maxHeartbeats 2000000 in
omit [DecidableEq m] in
theorem gram (H : Matrix m n ℂ) :
    ∃ r : ℝ, 1 ≤ r ∧ (1 + Hᴴ * H).det = (r : ℂ) := by
  let h := Matrix.isHermitian_transpose_mul_self H
  let U : Matrix n n ℂ := h.eigenvectorUnitary
  have hu : Uᴴ * U = 1 := (Matrix.mem_unitaryGroup_iff').mp h.eigenvectorUnitary.2
  have hd : Uᴴ * (Hᴴ * H) * U = diagonal (RCLike.ofReal ∘ h.eigenvalues) :=
    h.star_mul_self_mul_eq_diagonal
  refine ⟨∏ i, (1 + h.eigenvalues i), ?_, ?_⟩
  · have aux (s : Finset n) : 1 ≤ ∏ i ∈ s, (1 + h.eigenvalues i) := by
      induction s using Finset.induction_on with
      | empty => simp
      | @insert i s hi ih =>
        rw [Finset.prod_insert hi]
        exact one_le_mul_of_one_le_of_one_le (le_add_of_nonneg_right (Matrix.eigenvalues_conjTranspose_mul_self_nonneg H i)) ih
    exact aux _
  rw [← similarity (1 + Hᴴ * H) U hu, Matrix.mul_add, Matrix.add_mul, Matrix.mul_one, hu, hd]
  rw [← Matrix.diagonal_one, Matrix.diagonal_add, Matrix.det_diagonal]
  simp [Function.comp_def]

theorem triangular [LinearOrder n] (C : Matrix n n ℂ) (h : ∀ i j, j ≤ i → C i j = 0)
    (c : ℂ) : (1 - c • C).det = 1 := by
  have u : (1 - c • C).BlockTriangular id := by
    intro i j hij
    have e : j < i := hij
    simp [Matrix.one_apply,ne_of_gt e,h i j e.le]
  rw [Matrix.det_of_upperTriangular u]
  simp [h]
end Vacuum
#print axioms Vacuum.equalBranch
#print axioms Vacuum.similarity
#print axioms Vacuum.gauge
#print axioms Vacuum.gram
#print axioms Vacuum.triangular
