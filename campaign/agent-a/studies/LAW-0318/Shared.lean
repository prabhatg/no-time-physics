import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Logic.Relation
namespace Shared
open Finset
variable {V I : Type}

-- Edges point along the nonzero change of electric flux, multiplicity positive.
-- Weak Gauss equation tested against every vertex indicator.
def support (a b : I → V) (p : I → ℕ) (u v : V) : Prop :=
  ∃ i, 0 < p i ∧ a i = u ∧ b i = v

theorem string [Fintype I] (a b : I → V) (p : I → ℕ) (x y : V)
    (gauss : ∀ f : V → ℤ, ∑ i, (p i : ℤ)*(f (a i) - f (b i)) = f x - f y) :
    Relation.ReflTransGen (support a b p) x y := by
  classical
  let R := Relation.ReflTransGen (support a b p) x
  let f : V → ℤ := fun z => if R z then 1 else 0
  by_contra h
  have no : ¬ R y := h
  have yes : R x := Relation.ReflTransGen.refl
  have total : (∑ i, (p i : ℤ)*(f (a i)-f (b i))) ≤ 0 := by
    apply sum_nonpos
    intro i _
    by_cases pi : p i = 0
    · simp [pi]
    apply mul_nonpos_of_nonneg_of_nonpos (by omega)
    by_cases ra : R (a i)
    · have rb : R (b i) := Relation.ReflTransGen.tail ra ⟨i,by omega,rfl,rfl⟩
      simp [f,ra,rb]
    · simp [f,ra]; split <;> norm_num
  rw [gauss] at total
  simp [f,no,yes] at total

theorem selection (c : ℝ) (a b : ℤ)
    (comm : a*c=c*b) (nz : c ≠ 0) : a=b := by
  have h : ((a:ℝ)-b)*c=0 := by linarith
  exact_mod_cast sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right nz)

-- Flux and other matter together are traced. Their labels determine the tag.
theorem orthogonal [Fintype I] (tag : I → V) (x y : V) (ne : x ≠ y)
    (a b : I → ℝ) (ha : ∀ i, a i ≠ 0 → tag i = x)
    (hb : ∀ i, b i ≠ 0 → tag i = y) : ∑ i, a i * b i = 0 := by
  apply sum_eq_zero
  intro i _
  by_cases h : a i = 0
  · simp [h]
  by_cases k : b i = 0
  · simp [k]
  exact (ne ((ha i h).symm.trans (hb i k))).elim

def neighbor (cut thin : V → Prop) (lt : V → V → Prop) (x y : V) : Prop :=
  x ≠ y ∧ cut x ∧ cut y ∧ ∃ z, thin z ∧ ∀ u, cut u → (lt u z ↔ u=x ∨ u=y)

theorem symmetric (cut thin : V → Prop) (lt : V → V → Prop) (x y : V)
    (h : neighbor cut thin lt x y) : neighbor cut thin lt y x := by
  obtain ⟨ne,a,b,z,c,d⟩ := h
  exact ⟨Ne.symm ne,b,a,z,c,fun u hu => (d u hu).trans or_comm⟩

theorem relabel (cut thin : V → Prop) (lt : V → V → Prop)
    (A T : I → Prop) (r : I → I → Prop) (e : V ≃ I)
    (a : ∀ i, cut i ↔ A (e i)) (t : ∀ i, thin i ↔ T (e i))
    (l : ∀ i j, lt i j ↔ r (e i) (e j)) (x y : V)
    (h : neighbor cut thin lt x y) : neighbor A T r (e x) (e y) := by
  obtain ⟨ne,u,v,z,c,d⟩ := h
  refine ⟨e.injective.ne ne,(a x).mp u,(a y).mp v,e z,(t z).mp c,?_⟩
  intro j
  obtain ⟨i,rfl⟩ := e.surjective j
  intro ai
  rw [← l, d i ((a i).mpr ai)]
  simp

theorem thickness [Fintype V] [Fintype I] (e : V ≃ I)
    (predV : V → Prop) (predI : I → Prop) [DecidablePred predV] [DecidablePred predI]
    (h : ∀ i, predV i ↔ predI (e i)) :
    (univ.filter predV).card = (univ.filter predI).card := by
  apply card_bij (fun i _ => e i)
  · intro i hi; simp_all
  · intro i _ j _ hh; exact e.injective hh
  · intro j hj
    obtain ⟨i,rfl⟩ := e.surjective j
    exact ⟨i,by simpa [h] using hj,rfl⟩

theorem div_center (l r n s : ℝ) (h : r-l = n-(1-s)/2) :
    (r-s/4)-(l+s/4) = n-1/2 := by linarith

theorem reflection (l s q : ℝ) :
    (-l+(s-1)/2-s/4+(1/2-q))^2=(l-s/4+q)^2 := by ring

theorem original_residual (l s q : ℝ) :
    (-l+(s-1)/2+(1/2-q))^2-(l+q)^2=s^2/4-s*(l+q) := by ring

theorem periodic (l q : ℝ) : (l-1+(q+1))^2=(l+q)^2 := by ring

theorem gradient (a b c d : ℝ) : (a-b)+(b-c)-((a-d)+(d-c))=0 := by ring

theorem elbow (x y p q : ℝ) : (x+p)*(y+q)-(x*q+y*p+x*y)=p*q := by ring
end Shared
#print axioms Shared.string
#print axioms Shared.selection
#print axioms Shared.orthogonal
#print axioms Shared.symmetric
#print axioms Shared.relabel
#print axioms Shared.thickness
#print axioms Shared.div_center
#print axioms Shared.reflection
#print axioms Shared.original_residual
#print axioms Shared.periodic
#print axioms Shared.gradient
#print axioms Shared.elbow
