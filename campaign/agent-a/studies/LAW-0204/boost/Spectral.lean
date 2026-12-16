import Std

-- Integer numerators with a common positive scale for any finite sum.
theorem weights_nonnegative (xs : List Int) (h : ∀ x ∈ xs, 0 ≤ x) : 0 ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : 0 ≤ x := h x (by simp)
    have hy : 0 ≤ xs.sum := ih (by
      intro y hy
      exact h y (by simp [hy]))
    simp only [List.sum_cons]
    omega

theorem pole_obstruction (pole uv : Int) (xs : List Int)
    (h : ∀ x ∈ xs, 0 ≤ x) (hgap : uv < pole) : uv ≠ pole + xs.sum := by
  have hs := weights_nonnegative xs h
  omega

theorem trace_connection (s u a : Int) (h : u ≠ s) : u + a - a ≠ s := by
  omega

-- Cost-independent correction at two distinct inverse costs.
theorem no_double_repair (r a : Int) (b c : Int) (h : b ≠ c)
    (p : r + b*a = 0) (q : r + c*a = 0) : r = 0 := by
  have z : (b-c)*a = 0 := by rw [Int.sub_mul]; omega
  have t := Int.mul_eq_zero.mp z
  rcases t with ht | ht
  · omega
  · subst a; simp at p; exact p
#print axioms pole_obstruction
#print axioms no_double_repair
