import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Tactic.Linarith
namespace Recovery
variable {K E F : Type} [RCLike K] [NormedAddCommGroup E] [NormedAddCommGroup F]
  [InnerProductSpace K E] [InnerProductSpace K F] [CompleteSpace E] [CompleteSpace F]
open ContinuousLinearMap
theorem defect (V : E →ₗᵢ[K] F) (y : F) :
    ‖y - V (adjoint V.toContinuousLinearMap y)‖ ^ 2 =
      ‖y‖^2 - ‖adjoint V.toContinuousLinearMap y‖^2 := by
  have h := adjoint_inner_left V.toContinuousLinearMap
      (adjoint V.toContinuousLinearMap y) y
  rw [norm_sub_sq (𝕜 := K), V.norm_map]
  change _ = inner (𝕜 := K) y (V (adjoint V.toContinuousLinearMap y)) at h
  rw [← h, inner_self_eq_norm_sq]
  ring

theorem exact (V : E →ₗᵢ[K] F) (U : F →ₗᵢ[K] F) (x : E) :
    ‖adjoint V.toContinuousLinearMap (U (V x))‖ = ‖x‖ ↔
    U (V x) = V (adjoint V.toContinuousLinearMap (U (V x))) := by
  have h := defect V (U (V x))
  rw [U.norm_map, V.norm_map] at h
  constructor
  · intro e
    rw [e, sub_self] at h
    exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp h))
  · intro e
    have a := congrArg norm e
    rw [U.norm_map,V.norm_map,V.norm_map] at a
    exact a.symm
end Recovery
#print axioms Recovery.defect
#print axioms Recovery.exact

namespace Recovery
open Finset
-- One-excitation sector. A sign is a local pi phase on arm i.
variable {ι K : Type} [DecidableEq ι] [Fintype ι] [RCLike K]
def flip (i : ι) (x : ι → K) (j : ι) : K := if j = i then -x j else x j
theorem full_space (S : Submodule K (ι → K))
    (phase : ∀ i x, x ∈ S → flip i x ∈ S)
    (swap : ∀ i j x, x ∈ S → (fun k => x (Equiv.swap i j k)) ∈ S)
    (x : ι → K) (hx : x ∈ S) (hne : x ≠ 0) : S = ⊤ := by
  have ex : ∃ i, x i ≠ 0 := by
    by_contra! h
    exact hne (funext h)
  obtain ⟨i,hi⟩ := ex
  have basis : (fun k => if k = i then (1:K) else 0) ∈ S := by
    have h := S.smul_mem (2*x i)⁻¹ (S.sub_mem hx (phase i x hx))
    convert h using 1
    funext k
    by_cases hk : k = i
    · subst k
      simp [flip, ← two_mul,hi, ← mul_assoc]
    · simp [flip,hk]
  have each (j : ι) : (fun k => if k = j then (1:K) else 0) ∈ S := by
    have b := swap j i _ basis
    convert b using 1
    funext k
    have e : Equiv.swap j i k = i ↔ k=j := by
      rw [← Equiv.eq_symm_apply]; simp
    simp [e]
  apply eq_top_iff.mpr
  intro y _
  have sy : (∑ j : ι, y j • (fun k => if k = j then (1:K) else 0)) ∈ S := by
    exact S.sum_mem (fun j _ => S.smul_mem (y j) (each j))
  convert sy using 1
  funext k
  simp [Finset.sum_apply]
end Recovery
#print axioms Recovery.full_space
