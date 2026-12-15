import Std
namespace ScalarTail

-- Weighted Young bound per child-parent edge, after clearing denominator.
theorem schurEdge (D f x y : Int) :
    2*D*f*x*y ≤ D*D*y*y + f*f*x*x := by
  have h : D*D*y*y + f*f*x*x - 2*D*f*x*y =
      (D*y-f*x)*(D*y-f*x) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg,
      Int.neg_mul, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    <;> simp only [← Int.mul_assoc] <;> omega
  have hp : 0 ≤ (D*y-f*x)*(D*y-f*x) := by
    by_cases hy : 0 ≤ D*y-f*x
    · exact Int.mul_nonneg hy hy
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  omega

-- Each triple (child diagonal, parent shift, hopping term) is in common units.
def credit (xs : List (Int × Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (a,b,c)::ys => a+b-c+credit ys

theorem sumEdges (xs : List (Int × Int × Int))
    (h : ∀ t ∈ xs, t.2.2 ≤ t.1+t.2.1) : 0 ≤ credit xs := by
  induction xs with
  | nil => simp [credit]
  | cons t ts ih =>
    obtain ⟨a,b,c⟩ := t
    have hc : c ≤ a+b := h (a,b,c) (by simp)
    have ht := ih (fun t hh => h t (by simp [hh]))
    simp only [credit]
    omega

-- Shifted principal block plus every nonnegative Schur credit.
theorem fullLower (base extra : Int) (xs : List (Int × Int × Int))
    (hb : 0 ≤ base) (he : 0 ≤ extra)
    (h : ∀ t ∈ xs, t.2.2 ≤ t.1+t.2.1) :
    0 ≤ base+extra+credit xs := by
  have hx := sumEdges xs h
  omega

#print axioms schurEdge
#print axioms sumEdges
#print axioms fullLower
end ScalarTail
