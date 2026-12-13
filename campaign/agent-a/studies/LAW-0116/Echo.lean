import Std
namespace Echo
abbrev Pair := Int × Int

-- Twice the oriented area is a sum of wedges over consecutive points.
def wedge (x y : Pair) : Int := x.1*y.2 - x.2*y.1
def sumEdges (es : List (Pair × Pair)) := (es.map fun e => wedge e.1 e.2).sum
theorem reverseEdges (es : List (Pair × Pair)) :
    sumEdges (es.map Prod.swap) = -sumEdges es := by
  induction es with
  | nil => rfl
  | cons a es ih =>
    unfold sumEdges at ih ⊢
    simp only [List.map_cons,List.sum_cons,Prod.swap, wedge, Int.mul_comm a.2.1 a.1.2,
      Int.mul_comm a.2.2 a.1.1] at ih ⊢
    omega

-- Columns are cosine and sine coefficients after dropping a common phase.
theorem determinant (e k : Int) :
    wedge (1-e,k) (1+e,-k) = -2*k := by
  simp only [wedge,Int.mul_neg,Int.sub_mul,Int.one_mul,Int.mul_add,Int.mul_one,Int.mul_comm k e]
  omega

theorem magnitude (x k : Int) : x*x + (-k)*(-k) = x*x + k*k := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

-- Every scalar summary invariant under the sign flip fails on this pair.
theorem missingSign {S : Type} (record : Int → S) (k : Int) (pos : 0 < k)
    (same : record k = record (-k)) :
    ¬ ∃ g : S → Int, g (record k) = -2*k ∧ g (record (-k)) = 2*k := by
  rintro ⟨g,h,j⟩
  rw [same] at h
  omega

#print axioms reverseEdges
#print axioms determinant
#print axioms magnitude
#print axioms missingSign
end Echo
