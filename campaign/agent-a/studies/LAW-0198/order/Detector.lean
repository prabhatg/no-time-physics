import Std
namespace Meter

-- Unnormalized weights for one remaining excitation.
inductive Run : Nat → List Nat → Nat → Prop
| stop (q : Nat) : Run q [] q
| step {q r y : Nat} {tail : List Nat} (hit : Nat)
    (h : q = hit + r) (next : Run r tail y) : Run q (hit::tail) y

theorem balance {q y : Nat} {l : List Nat} (h : Run q l y) :
    l.sum + y = q := by
  induction h with
  | stop => simp
  | step hit h _ ih => rw [List.sum_cons]; omega

theorem spent {q y : Nat} {l : List Nat} (h : Run q l y) (all : l.sum=q) :
    y=0 := by have t := balance h; omega

-- Energy costs in common units. The incident energy here is one per preparation.
theorem triple (acc loss incoming supply : Nat)
    (norm : acc + loss = incoming)
    (energy : acc + 3*loss ≤ incoming + supply) :
    2*loss ≤ supply := by omega

-- If asymptotic energy is bounded above by 2.6 per preparation.
theorem need (acc loss incoming : Nat)
    (norm : acc + loss = incoming)
    (discard : 5*loss > 4*incoming) :
    13*incoming < 5*(acc+3*loss) := by omega

-- Componentwise positive-vector test for a symmetric nonnegative matrix.
-- Clear denominators. Apply to each row, bounding absolute eigenvector
-- components by the maximal scaled component times the witness weights.
theorem majorant (a x y : Nat → Nat) (c : Nat) (m : List Nat)
    (dominates : ∀ i, x i ≤ c * y i) :
    (m.map (fun i => a i * x i)).sum ≤ c * (m.map (fun i => a i * y i)).sum := by
  induction m with
  | nil => simp
  | cons i m ih =>
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    apply Nat.add_le_add _ ih
    rw [Nat.mul_left_comm c (a i) (y i)]
    exact Nat.mul_le_mul_left (a i) (dominates i)

theorem schur (e u c v : Nat) (hc : 0<c) (hv : 0<v)
    (eigen : e*(c*v) ≤ c*(u*v)) : e≤u := by
  rw [Nat.mul_left_comm c u v] at eigen
  exact Nat.le_of_mul_le_mul_right eigen (Nat.mul_pos hc hv)

#print axioms balance
#print axioms spent
#print axioms triple
#print axioms need
#print axioms majorant
#print axioms schur
end Meter

namespace Meter
-- The same initial stationary apparatus eigenstate enters both amplitudes.
-- Each common final energy label eliminates one of the two inputs.
theorem invisible {I : Type} (g e a : Int) (hne : g ≠ e)
    (E : I → Int)
    (u v : I → Int)
    (low : ∀ i, g+a ≠ E i → u i = 0)
    (high : ∀ i, e+a ≠ E i → v i = 0)
    (s : List I) :
    (s.map (fun i => u i * v i)).sum = 0 := by
  induction s with
  | nil => simp
  | cons i s ih =>
    rw [List.map_cons, List.sum_cons, ih]
    by_cases q : g+a = E i
    · have h := high i (by omega)
      simp [h]
    · simp [low i q]
#print axioms invisible
end Meter
