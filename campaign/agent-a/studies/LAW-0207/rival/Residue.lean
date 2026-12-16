import Std

-- Scale each tilt to integers with one common denominator. The third
-- coordinate already includes the weighted mean subtraction.
def sumBy (xs : List (Int × Int × Int)) (f : Int × Int × Int → Int) :=
  (xs.map f).sum

theorem affineBound (xs : List (Int × Int × Int))
    (h : ∀ a ∈ xs, a.1 + a.2.1 ≤ a.2.2) :
    sumBy xs (fun a => a.1) + sumBy xs (fun a => a.2.1) ≤
      sumBy xs (fun a => a.2.2) := by
  unfold sumBy
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have p := h a (by simp)
    have q := ih (by intro b hb; exact h b (by simp [hb]))
    simp only [List.map_cons, List.sum_cons]
    omega

theorem straddle (x y z : Int) (h : x < y) (g : x+y=2*z) :
    x < z ∧ z < y := by omega

-- The inverse derivative in the new model cannot be smaller if only
-- nonnegative unknown spectral weights and kinetic terms are added.
theorem widthMonotone (d u w : Int) (hu : 0 ≤ u) (hw : 0 ≤ w) :
    d*w ≤ (d+u)*w := by
  rw [Int.add_mul]
  have := Int.mul_nonneg hu hw
  omega

-- A value and a Ward-contracted divided difference at two unequal
-- points simply reconstruct the other value.
theorem ward (a b c d h x y : Int) (l : (x-y)*h=a-b)
    (r : (x-y)*h=c-d) (g : a=c) : b=d := by omega

#print axioms affineBound
#print axioms straddle
#print axioms widthMonotone
#print axioms ward
