import Std
namespace Sparse

-- Missing a required ordered tuple bounds the number of successful readings.
-- An integer number of marked tuples is supplied per detector realization.
theorem firstMoment (trials : List (Nat × Nat))
    (hitbinary : ∀ p ∈ trials, p.1 ≤ 1)
    (needed : ∀ p ∈ trials, p.1 = 1 → 0 < p.2) :
    (trials.map Prod.fst).sum ≤ (trials.map Prod.snd).sum := by
  induction trials with
  | nil => simp
  | cons p tail ih =>
    have b := hitbinary p (by simp)
    have c := needed p (by simp)
    have r := ih (by intro q h; exact hitbinary q (by simp [h]))
      (by intro q h; exact needed q (by simp [h]))
    simp only [List.map_cons,List.sum_cons]
    omega

-- Counts over the complete Cartesian product, for disjoint role choices.
theorem productMoment (a b : List Nat) :
    (a.map (fun x => (b.map (fun y => x*y)).sum)).sum = a.sum * b.sum := by
  have row (x : Nat) : (b.map (fun y => x*y)).sum = x * b.sum := by
    induction b with
    | nil => simp
    | cons y tail ih => simp [ih, Nat.mul_add]
  induction a with
  | nil => simp
  | cons x tail ih =>
    rw [List.map_cons,List.sum_cons,row,ih,List.sum_cons,Nat.add_mul]

-- Strict and null-inclusive product orders give opposite boost trends.
-- This only bounds chain increments. Axis paths and diagonals attain
-- the two bounds on a rectangular null lattice.
theorem weakStep (x y u v : Nat) (a : x ≤ u) (b : y ≤ v)
    (c : x ≠ u ∨ y ≠ v) : x + y + 1 ≤ u + v := by omega

theorem strictStep (x y u v : Nat) (a : x < u) (b : y < v) :
    min x y + 1 ≤ min u v := by omega

#print axioms firstMoment
#print axioms productMoment
#print axioms weakStep
#print axioms strictStep
end Sparse
