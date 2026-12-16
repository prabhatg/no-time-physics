import Std
namespace Rival

-- Cleared pointwise inequalities aggregate over any rational atomic measure.
theorem dual (l : List (Int × Int)) (h : ∀ i ∈ l, i.1 ≤ i.2) :
    (l.map Prod.fst).sum ≤ (l.map Prod.snd).sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have u := h a (by simp)
    have v := ih (fun i m => h i (by simp [m]))
    simp only [List.map_cons, List.sum_cons]
    omega

theorem squareBound (a b c : Int) (h : a ≥ b) :
    0 ≤ (a-b)*(c*c) :=
  by
    apply Int.mul_nonneg (by omega)
    by_cases g : c ≥ 0
    · exact Int.mul_nonneg g g
    · have w : -c ≥ 0 := by omega
      simpa only [Int.neg_mul_neg] using Int.mul_nonneg w w

def product : List Nat → Nat
  | [] => 1
  | a::l => a * product l

-- If the eight interpolating nodes are at least one, each factor t-z_i
-- is bounded by t+x for x≥-1. This controls the compensating atoms.
theorem factors (l : List (Nat × Nat)) (h : ∀ i ∈ l, i.1 ≤ i.2) :
    product (l.map Prod.fst) ≤ product (l.map Prod.snd) := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have u := h a (by simp)
    have v := ih (fun i m => h i (by simp [m]))
    simp only [List.map_cons,product]
    exact Nat.mul_le_mul u v

-- Strict increase of b/(u+b) and finite support lower bound.
theorem increase (u b c : Int) (h : b > c) (a : u > 0) :
    b*(u+c) > c*(u+b) := by
  have g := Int.mul_pos (show b-c>0 by omega) a
  rw [Int.sub_mul] at g
  rw [Int.mul_add,Int.mul_add,Int.mul_comm c b]
  omega

theorem highBand (a b : Int) (h : a ≤ 16) (g : b ≥ 1600) :
    100*b > 99*(a+b) := by omega

theorem commonFails (a b m : Int) (p : a > 0) (h : 100*b ≥ 103*a)
    (u : 100*m ≤ 101*a) (l : 100*m ≥ 99*b) : False := by omega

#print axioms dual
#print axioms squareBound
#print axioms factors
#print axioms increase
#print axioms highBand
#print axioms commonFails
end Rival
