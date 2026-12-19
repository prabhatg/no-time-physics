import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Flux
open Finset
variable {ι Z G : Type} [CommGroup Z] [Group G]
def hol (s : Finset ι) (z : ι → Z) (w : ι → ℤ) := ∏ i ∈ s, z i ^ (w i)
theorem subdivision (s : Finset ι) (z : ι → Z) (w a b : ι → ℤ)
    (h : ∀ i ∈ s, w i = a i + b i) : hol s z w = hol s z a * hol s z b := by
  unfold hol
  rw [← prod_mul_distrib]
  exact prod_congr rfl (fun i hi => by rw [h i hi,zpow_add])
theorem disjoint [DecidableEq ι] (s t : Finset ι) (z : ι → Z) (h : Disjoint s t) :
    (∏ i ∈ s ∪ t, z i) = (∏ i ∈ s, z i)*(∏ i ∈ t, z i) := prod_union h
theorem octet (s : Finset ι) (z : ι → Z) (w : ι → ℤ) (j : Z →* G)
    (central : ∀ g x, j g * x = x * j g) (x : G) :
    j (hol s z w) * x * (j (hol s z w))⁻¹ = x := by
  rw [central];simp [mul_assoc]
theorem finiteMark (f : ℝ) : (1-f)*1 + f/2*(-1/2) + f/2*(-1/2) = 1-3*f/2 := by ring
theorem splitMean (f : ℝ) (a b : ℕ) :
    (1-3*f/2)^(a+b) = (1-3*f/2)^a*(1-3*f/2)^b := pow_add _ _ _
theorem cartan (u h v : ℝ) (hh : 0 ≤ h) (hv : 0 ≤ v) :
    1/4 ≤ (1+3*h)/4 ∧ u/2 ≤ (u+v)/2 := by constructor <;> linarith

-- Lower bounds for completely general electric label strings with prescribed ends.
section
variable {X : Type} (d : X → X → ℝ) (c : X → ℝ)
noncomputable def walk (x y : X) : List X → ℝ
  | [] => d x y
  | z::l => d x z + c z + walk z y l
variable (o : X) (b : ℝ) (db : ∀ x y, x ≠ y → b ≤ d x y)
    (dn : ∀ x y, 0 ≤ d x y) (cn : ∀ x, 0 ≤ c x) (gap : ∀ x, x ≠ o → 1 ≤ c x)
include dn cn in
theorem nonneg (x y : X) (l : List X) : 0 ≤ walk d c x y l := by
  induction l generalizing x with
  | nil => exact dn x y
  | cons z l ih => rw [walk];exact add_nonneg (add_nonneg (dn x z) (cn z)) (ih z)
include dn cn db in
theorem change (x y : X) (l : List X) (h : x ≠ y) : b ≤ walk d c x y l := by
  induction l generalizing x with
  | nil => exact db x y h
  | cons z l ih =>
    rw [walk]
    by_cases k : x = z
    · subst z;linarith [dn x x,cn x,ih x h]
    · linarith [db x z k,cn z,nonneg d c dn cn z y l]
include dn cn db gap in
theorem charge (x : X) (l : List X) :
    min (d x o) (2*b+1) ≤ walk d c x o l := by
  induction l generalizing x with
  | nil => exact min_le_left _ _
  | cons z l ih =>
    rw [walk]
    by_cases e : z = o
    · subst z;exact (min_le_left _ _).trans (by linarith [cn o,nonneg d c dn cn o o l])
    by_cases a : x = z
    · subst z; linarith [dn x x,cn x,ih x]
    · exact (min_le_right _ _).trans (by linarith [db x z a,gap z e,change d c b db dn cn z o l e])
include dn db gap in
theorem connected (x y : X) (l : List X) (h : x ≠ y) (live : o ∉ l) :
    b + l.length ≤ walk d c x y l := by
  induction l generalizing x with
  | nil => simpa [walk] using db x y h
  | cons z l ih =>
    simp only [List.mem_cons,not_or] at live
    rw [walk,List.length_cons,Nat.cast_add,Nat.cast_one]
    have flat : (l.length : ℝ) ≤ walk d c z y l := by
      clear ih h
      induction l generalizing z with
      | nil => simpa [walk] using dn z y
      | cons w l ih =>
        simp only [List.mem_cons,not_or] at live
        rw [walk,List.length_cons,Nat.cast_add,Nat.cast_one]
        linarith [dn z w,gap w (Ne.symm live.2.1),ih w ⟨live.2.1,live.2.2⟩]
    by_cases k : z = y
    · subst z;linarith [db x y h,gap y (Ne.symm live.1)]
    · linarith [dn x z,gap z (Ne.symm live.1),ih z k live.2]
theorem split (x y z : X) (l r : List X) :
    walk d c x y (l ++ z::r) = walk d c x z l + c z + walk d c z y r := by
  induction l generalizing x with
  | nil => simp [walk]
  | cons t l ih => simp only [List.cons_append,walk,ih]; ring
theorem flip (sym : ∀ x y, d x y = d y x) (x y : X) (l : List X) :
    walk d c x y l = walk d c y x l.reverse := by
  induction l generalizing x with
  | nil => exact sym x y
  | cons z l ih =>
    rw [walk,List.reverse_cons,split,walk,sym x z,ih];ring
include dn in
theorem pure (x : X) (l : List X) (same : ∀ i ∈ l, i = x) :
    l.length * c x ≤ walk d c x x l := by
  induction l with
  | nil => simpa [walk] using dn x x
  | cons z l ih =>
    have e : z = x := same z (by simp)
    subst z
    rw [walk,List.length_cons,Nat.cast_add,Nat.cast_one]
    linarith [dn x x,ih (fun i hi => same i (by simp [hi]))]
include db dn cn gap in
theorem pair (sym : ∀ x y, d x y = d y x) (x : X) (l : List X) :
    min (l.length * c x) (min (l.length + 2*b) (2*min (d x o) (2*b+1))) ≤
      walk d c x x l := by
  by_cases dead : o ∈ l
  · obtain ⟨u,v,h⟩ := List.append_of_mem dead
    rw [h,split,flip d c sym o x]
    apply (min_le_right _ _).trans
    apply (min_le_right _ _).trans
    linarith [charge d c o b db dn cn gap x u, charge d c o b db dn cn gap x v.reverse,cn o]
  by_cases same : ∀ i ∈ l, i = x
  · exact (min_le_left _ _).trans (pure d c dn x l same)
  push_neg at same
  obtain ⟨z,hz,e⟩ := same
  obtain ⟨u,v,h⟩ := List.append_of_mem hz
  rw [h] at dead
  simp only [List.mem_append,List.mem_cons,not_or] at dead
  apply (min_le_right _ _).trans
  apply (min_le_left _ _).trans
  rw [h,split,List.length_append,List.length_cons,Nat.cast_add,Nat.cast_add,Nat.cast_one]
  linarith [connected d c o b db dn gap x z u (Ne.symm e) dead.1,
    connected d c o b db dn gap z x v e dead.2.2,gap z (Ne.symm dead.2.1)]
end

theorem areaOrBoundary (A P H a b F D : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : 0 ≤ H) (u : H ≤ A) (pos : 0 < A) (f : A-H ≤ F) (g : P*H ≤ A*D) :
    min (a*A) (b*P) ≤ a*F+b*D := by
  apply le_of_mul_le_mul_left _ pos
  have p := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left f ha) pos.le
  have q := mul_le_mul_of_nonneg_left g hb
  have x := mul_le_mul_of_nonneg_left (min_le_left (a*A) (b*P)) (sub_nonneg.mpr u)
  have y := mul_le_mul_of_nonneg_left (min_le_right (a*A) (b*P)) h
  linarith
theorem observer (p q t : ℝ) (ht : 0 < t) :
    (p*t)*(q/t) = p*q := by field_simp;ring
theorem excess (p q : ℝ) (h : p ≠ q) : 4*p*q < (p+q)^2 := by
  nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr h)]
theorem tilt (a b c d : ℝ) (h : a < b) (g : c < d) : a*d+b*c < a*c+b*d := by
  nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr g)]
theorem ratio (x y : ℝ) (hx : 0 ≤ x) (h : x < y) :
    (y+8)*(x+2)^2 < (x+8)*(y+2)^2 := by
  have t : 0 < (y-x)*(x*y+8*(x+y)+28) := by
    have hy : 0 < y := by linarith
    exact mul_pos (sub_pos.mpr h) (by positivity)
  linarith
end Flux
#print axioms Flux.subdivision
#print axioms Flux.disjoint
#print axioms Flux.octet
#print axioms Flux.finiteMark
#print axioms Flux.splitMean
#print axioms Flux.cartan
#print axioms Flux.nonneg
#print axioms Flux.change
#print axioms Flux.charge
#print axioms Flux.connected
#print axioms Flux.split
#print axioms Flux.flip
#print axioms Flux.pure
#print axioms Flux.pair
#print axioms Flux.areaOrBoundary
#print axioms Flux.observer
#print axioms Flux.excess
#print axioms Flux.tilt
#print axioms Flux.ratio
