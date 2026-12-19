import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.TensorProduct.Basic
import Mathlib.Analysis.Normed.Operator.LinearIsometry
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Prod
namespace Ports
open Finset

theorem unitary_valence {K E F : Type} [Field K]
    [NormedAddCommGroup E] [NormedAddCommGroup F] [Module K E] [Module K F]
    {d k l : ℕ} (hd : 1 < d) (a : Module.finrank K E = d^k)
    (b : Module.finrank K F = d^l) (u : E ≃ₗᵢ[K] F) : k = l :=
  (pow_right_strictMono₀ hd).injective (a.symm.trans (u.toLinearEquiv.finrank_eq.trans b))

def energy {k : ℕ} (x : Fin k → ℤ) := ∑ i, (x i)^2
abbrev Shell (k : ℕ) := {x : Fin k → ℤ // energy x = 1}
def spike {k : ℕ} (p : Fin k × Bool) : Shell k :=
  ⟨fun j => if j = p.1 then if p.2 then 1 else -1 else 0, by
    unfold energy
    rw [sum_eq_single p.1]
    · cases h : p.2 <;> simp [h]
    · intro i _ ne; simp [ne]
    · simp⟩

theorem spike_exact {k : ℕ} : Function.Bijective (@spike k) := by
  constructor
  · rintro ⟨i,b⟩ ⟨j,c⟩ e
    have h := congrFun (congrArg Subtype.val e) i
    by_cases a : i = j
    · subst j; cases b <;> cases c <;> first | rfl | norm_num [spike] at h
    · cases b <;> simp [spike,a] at h
  · rintro ⟨x,hx⟩
    unfold energy at hx
    have ex : ∃ i, x i ≠ 0 := by
      by_contra! h
      simp [h] at hx
    obtain ⟨i,hi⟩ := ex
    have low : 1 ≤ x i ^ 2 := by
      have : 0 < x i ^ 2 := sq_pos_of_ne_zero hi
      omega
    have high : x i ^ 2 ≤ 1 := by
      rw [← hx]
      exact single_le_sum (f := fun j => (x j)^2) (fun j _ => sq_nonneg _) (mem_univ i)
    have sign : x i = 1 ∨ x i = -1 := by
      by_cases a : 1 < x i
      · nlinarith
      by_cases b : x i < -1
      · nlinarith
      omega
    refine ⟨(i,decide (x i = 1)), Subtype.ext (funext fun j => ?_)⟩
    by_cases ji : j=i
    · subst j; rcases sign with h|h <;> simp [spike,h]
    · have hpair : x i ^ 2 + x j ^ 2 ≤ 1 := by
        rw [← hx]
        have le := sum_le_sum_of_subset_of_nonneg (f := fun z => (x z)^2)
          (subset_univ ({i,j} : Finset (Fin k))) (fun z _ _ => sq_nonneg _)
        simpa [Ne.symm ji] using le
      have zero : x j = 0 := by nlinarith
      simp [spike,ji,zero]

noncomputable def shellEquiv (k : ℕ) : (Fin k × Bool) ≃ Shell k :=
  Equiv.ofBijective _ spike_exact

theorem flux_valence {k l : ℕ} (e : (Fin k → ℤ) ≃ (Fin l → ℤ))
    (h : ∀ x, energy (e x) = energy x) : k = l := by
  let r : Shell k ≃ Shell l :=
    { toFun := fun x => ⟨e x, (h x).trans x.property⟩
      invFun := fun y => ⟨e.symm y, by rw [← h, e.apply_symm_apply]; exact y.property⟩
      left_inv := fun x => Subtype.ext (e.symm_apply_apply x)
      right_inv := fun y => Subtype.ext (e.apply_symm_apply y) }
  have c := Fintype.card_congr (((shellEquiv k).trans r).trans (shellEquiv l).symm)
  simp at c
  omega

theorem disjoint {K A B C D : Type} [CommSemiring K] [AddCommMonoid A]
    [AddCommMonoid B] [AddCommMonoid C] [AddCommMonoid D]
    [Module K A] [Module K B] [Module K C] [Module K D]
    (f : A →ₗ[K] C) (g : B →ₗ[K] D) :
    TensorProduct.map f (LinearMap.id : D →ₗ[K] D) ∘ₗ
      TensorProduct.map (LinearMap.id : A →ₗ[K] A) g =
    TensorProduct.map (LinearMap.id : C →ₗ[K] C) g ∘ₗ
      TensorProduct.map f (LinearMap.id : B →ₗ[K] B) := by
  rw [← TensorProduct.map_comp, ← TensorProduct.map_comp]
  simp

theorem scalar_repair {K A B : Type} [Field K] [AddCommGroup A]
    [AddCommGroup B] [Module K A] [Module K B]
    (f : A →ₗ[K] B) (x : A) (hx : x ≠ 0) (h : f x = 0) (c : K) :
    ¬Function.Injective (c • f) := by
  intro hi
  apply hx
  apply hi
  simp [h]
end Ports
#print axioms Ports.unitary_valence
#print axioms Ports.spike
#print axioms Ports.spike_exact
#print axioms Ports.shellEquiv
#print axioms Ports.flux_valence
#print axioms Ports.disjoint
#print axioms Ports.scalar_repair
