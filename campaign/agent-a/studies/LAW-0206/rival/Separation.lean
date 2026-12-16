import Std

-- A finite sum of nonnegative common-denominator witness contributions
-- vanishes only if every contribution vanishes.
theorem zeroSupport (xs : List Nat) (h : xs.sum = 0) :
    ∀ x ∈ xs, x = 0 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
      simp only [List.sum_cons] at h
      have hu : x = 0 := by omega
      have hv : xs.sum = 0 := by omega
      intro y hy
      cases List.mem_cons.mp hy with
      | inl e => exact e.trans hu
      | inr e => exact ih hv y e

-- The two weights are fixed by D(0),D(1) after the support is determined.
theorem twoWeights (x y u v : Int) (h : 4*x+y=4*u+v)
    (g : 8*x+5*y = 8*u+5*v) : x=u ∧ y=v := by omega

-- At unequal probes, C,H give only the original pair.
theorem dependent (C H L M q r : Int) (d : r ≠ q)
    (h : q*C+H = q*L+M) (g : r*C+H=r*L+M) : C=L ∧ H=M := by
  have p : (r-q)*(C-L) = 0 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have j : C=L := by
    rcases Int.mul_eq_zero.mp p with t|t
    · omega
    · omega
  rw [j] at h
  exact ⟨j, by omega⟩

#print axioms zeroSupport
#print axioms twoWeights
#print axioms dependent
