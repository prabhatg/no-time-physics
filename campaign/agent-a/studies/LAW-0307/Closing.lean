import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Closing
variable {𝕜 : Type} [Field 𝕜] [CharZero 𝕜]
open Finset
-- The real and imaginary components of the contracted vector are x,y.
theorem positive {H V : Type} [Fintype H] [Fintype V] (x y : H → V → ℝ) :
    0 ≤ ∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k) := by
  have h : (∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k)) =
      ∑ k, ((∑ i, x i k)^2+(∑ j, y j k)^2) := by
    simp only [pow_two, sum_add_distrib, sum_mul, mul_sum]
    congr 1
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, x i k * x j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, y i k * y j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
  rw [h]
  exact sum_nonneg (fun _ _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
-- An isometric matrix preserves all closing inner products under refinement.
omit [CharZero 𝕜] in
theorem cylinders {P Q : Type} [Fintype P] [Fintype Q] [DecidableEq P]
    (A B : P → Q → 𝕜) (x y : P → 𝕜)
    (iso : ∀ p r, ∑ q, A p q * B r q = if p=r then 1 else 0) :
    ∑ q, (∑ p, x p * A p q)*(∑ r, y r * B r q) = ∑ p, x p*y p := by
  have aux (p r : P) :
      ∑ q, x p * A p q * (y r * B r q) = (x p*y r)*(if p=r then 1 else 0) := by
    rw [← iso, mul_sum]
    exact sum_congr rfl (fun _ _ => by ring)
  simp only [sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [sum_comm]
  simp [aux, mul_ite]
theorem phaseAligned {C : Type} [Fintype C] (u v : C → ℝ)
    (hu : ∀ i, 0≤u i) (hv : ∀ i, 0≤v i)
    (orth : ∑ i, u i*v i=0) (i : C) : u i=0 ∨ v i=0 := by
  have h : u i*v i ≤ ∑ j, u j*v j :=
    single_le_sum (f:=fun j => u j*v j) (fun j _ => mul_nonneg (hu j) (hv j)) (mem_univ i)
  exact mul_eq_zero.mp (le_antisymm (orth ▸ h) (mul_nonneg (hu i) (hv i)))
omit [CharZero 𝕜] in
theorem uniqueOverlap {C : Type} [Fintype C] (u v : C → 𝕜) (z : C)
    (h : ∑ i, u i*v i=0) (hz : ∀ i, i≠z → u i*v i=0) : u z=0 ∨ v z=0 := by
  rw [sum_eq_single z (fun i _ hi => hz i hi) (fun hn => (hn (mem_univ _)).elim)] at h
  exact mul_eq_zero.mp h
theorem twins (k : ℕ) (x : 𝕜) (h : 0<k) (p : x≠0) : (k:𝕜)*x≠0 :=
  mul_ne_zero (by exact_mod_cast h.ne') p
theorem percolation (p : 𝕜) (h : (2*p*(1-p))*(1-p)^2=0) :
    p=0 ∨ p=1 := by
  rcases mul_eq_zero.mp h with a|a
  · rcases mul_eq_zero.mp a with b|b
    · exact Or.inl ((mul_eq_zero.mp b).resolve_left two_ne_zero)
    · exact Or.inr (sub_eq_zero.mp b).symm
  · exact Or.inr (sub_eq_zero.mp (sq_eq_zero_iff.mp a)).symm
omit [CharZero 𝕜] in
theorem signed (s : 𝕜) (h : 1+3*s=0) : 1+2*(1+3*s)+(1+6*s)=0 := by
  linear_combination 4*h
theorem coin (x y : ℝ) (h : x^2+y^2=x) :
    x^2+y^2+((1-x)^2+(-y)^2)=1 := by nlinarith
theorem uniqueSize (a b c : ℕ) (h : c+a=c+b) : a=b := Nat.add_left_cancel h
theorem layers {E : Type} (R : E → E → Prop) (d : E → ℕ)
    (inc : ∀ a b, R a b → d a<d b)
    (tie : ∀ a b, ¬R a b → ¬R b a → d a=d b) (a b : E) : R a b ↔ d a<d b := by
  refine ⟨inc a b,fun h => ?_⟩
  by_contra n
  have u := tie a b n (fun g => (Nat.lt_asymm h (inc b a g)))
  omega
theorem noLabs (a b c : ℕ) (h : a<b) (x : a=c) (y : b=c) : False := by omega
theorem factor (k n : ℝ) (p : 1≤k) (h : k≤n) :
    n*(k+1)^2≤k*(n+1)^2 := by
  have q : 1≤k*n := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr q)]
theorem robust (k a b x y r e : ℝ) (q : 0≤e)
    (m : a*b≤e) (n : 0≤x*y) (s : k*r^2=(k+1)^2*(a*b)*(x*y)) :
    2*k*r^2≤(k+1)^2*e*(x^2+y^2) := by
  have u := mul_le_mul_of_nonneg_right m n
  have v := mul_le_mul_of_nonneg_left (sq_nonneg (x-y)) q
  have g : 2*(a*b)*(x*y)≤e*(x^2+y^2) := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left g (sq_nonneg (k+1))]
theorem phase (a b : ℝ) : (a+b)^2≤2*(a^2+b^2) := by nlinarith [sq_nonneg (a-b)]
end Closing
#print axioms Closing.positive
#print axioms Closing.cylinders
#print axioms Closing.phaseAligned
#print axioms Closing.uniqueOverlap
#print axioms Closing.twins
#print axioms Closing.percolation
#print axioms Closing.signed
#print axioms Closing.coin
#print axioms Closing.uniqueSize
#print axioms Closing.layers
#print axioms Closing.noLabs
#print axioms Closing.factor
#print axioms Closing.robust
#print axioms Closing.phase
namespace Closing
-- An earlier alternative need only be recoverable as the size of a downset.
-- Same-size ideals are required to have equal numbers of internal relations.
theorem idealLayers {E : Type} [Fintype E] [DecidableEq E] (R : E → E → Prop)
    [DecidableRel R] (irr : ∀ a, ¬R a a) (tr : ∀ a b c, R a b → R b c → R a c)
    (d : E → ℕ) (pred : ∀ i, d i = (Finset.univ.filter (fun j => R j i)).card)
    (uniform : ∀ U V : Finset E,
      (∀ i ∈ U, ∀ j, R j i → j ∈ U) →
      (∀ i ∈ V, ∀ j, R j i → j ∈ V) →
      U.card = V.card → ∑ i ∈ U, d i = ∑ i ∈ V, d i)
    (a b : E) : R a b ↔ d a < d b := by
  apply layers R d
  · intro x y h
    rw [pred x,pred y]
    apply Finset.card_lt_card
    constructor
    · intro z hz
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hz ⊢
      exact tr z x y hz h
    · intro q
      have p := q (show x ∈ Finset.univ.filter (fun j => R j y) from
        Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩)
      exact irr x (Finset.mem_filter.mp p).2
  · intro x y h g
    let D := Finset.univ.filter (fun j => R j x ∨ R j y)
    have dl (j : E) : j ∈ D ↔ R j x ∨ R j y := by simp [D]
    have nx : x ∉ D := by rw [dl]; exact not_or.mpr ⟨irr x,h⟩
    have ny : y ∉ D := by rw [dl]; exact not_or.mpr ⟨g,irr y⟩
    have closed (z : E) (hz : z=x ∨ z=y) :
        ∀ i ∈ insert z D, ∀ j, R j i → j ∈ insert z D := by
      intro i hi j r
      apply Finset.mem_insert_of_mem
      rw [dl]
      rcases Finset.mem_insert.mp hi with e|e
      · subst i
        rcases hz with h₁|h₁
        · left; rwa [← h₁]
        · right; rwa [← h₁]
      · exact (dl i).mp e |>.imp (tr j i x r) (tr j i y r)
    have t := uniform (insert x D) (insert y D)
      (closed x (Or.inl rfl)) (closed y (Or.inr rfl))
      (by rw [Finset.card_insert_of_not_mem nx,Finset.card_insert_of_not_mem ny])
    rw [Finset.sum_insert nx,Finset.sum_insert ny] at t
    omega
end Closing
#print axioms Closing.idealLayers
