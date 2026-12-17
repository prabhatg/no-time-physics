import Std

-- Exact scaled updates preserve the budget when sum of the
-- partial-fraction coefficients equals the bare amount removed.
theorem transfer (weights shifts : List Int) (bare : Int)
    (norm : shifts.sum = bare) :
    (weights ++ shifts).sum = weights.sum + bare := by
  rw [← norm]
  induction weights with
  | nil => simp
  | cons x xs ih => simp [ih, Int.add_assoc]

-- Separate bound on each finite shift, in any common units.
theorem safeRows (xs : List (Int × Int)) (h : ∀ x ∈ xs, 0 < x.1 + x.2) :
    (xs.map (fun x => x.1 + x.2)).length = xs.length ∧
    ∀ v ∈ xs.map (fun x => x.1 + x.2), 0 < v := by
  constructor
  · simp
  · intro v hv
    obtain ⟨x,hx,rfl⟩ := List.mem_map.mp hv
    exact h x hx

-- Pinning factors kill an arbitrary rational numerator at any
-- listed reading, independently of the positive denominator.
theorem pins (xs : List Int) (x : Int) (h : x ∈ xs) :
    (xs.map (fun q => x-q)).foldr (· * ·) 1 = 0 := by
  induction xs with
  | nil => simp at h
  | cons y ys ih =>
    simp only [List.mem_cons] at h
    rcases h with h | h
    · simp [h]
    · simp [ih h]

-- For the energy shift, 101c < 1 means 101(1-c) > 100.
theorem gap (unit shift : Int) (h : 101*shift < unit) :
    100*unit < 101*(unit-shift) := by omega

#print axioms transfer
#print axioms safeRows
#print axioms pins
#print axioms gap
