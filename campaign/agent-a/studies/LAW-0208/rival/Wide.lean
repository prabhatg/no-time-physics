import Std

-- A bivariate envelope on nonnegative ordered-pair weights is
-- represented by a list of exact row contributions in common ticks.
theorem rows (xs : List (Int × Int))
    (h : ∀ v ∈ xs, v.1 ≤ v.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have p := h x (by simp)
    have q := ih (by intro y hy; exact h y (by simp [hy]))
    simp only [List.map_cons, List.sum_cons]
    omega

theorem squareBound (a b : Int) (h : 0 ≤ a) (g : a ≤ b) :
    a*a ≤ b*b := by
  have p := Int.mul_le_mul_of_nonneg_left g h
  have q := Int.mul_le_mul_of_nonneg_right g (show 0 ≤ b by omega)
  omega

theorem contact (W U x : Int) (h : 0 ≤ x) (g : W + x = U) :
    W ≤ U := by omega

#print axioms rows
#print axioms squareBound
#print axioms contact
