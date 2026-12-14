namespace Atiyah
-- The two coordinates are rationals with a common denominator.
-- x, y, z stand for paired rows 16,21,24 of the degree-seven column.
theorem residue (x y z d : Int)
    (e16 : 2*x = -81*d) (e21 : 2*y = 59*d) (e24 : z = -210*d) :
    x+3*y+z = -162*d := by omega

-- Linear functional on a correction space, additive on its zero fiber.
structure Witness (V W : Type) where
  zero : W
  origin : V
  plus : V → V → V
  test : V → W
  mapped : test origin = zero
  neutral : ∀ x y, test y = zero → test (plus x y) = test x
  source : V
  nonzero : test source ≠ zero

variable {V W : Type} (w : Witness V W)
theorem exclusion (changes : List V)
    (each : ∀ u ∈ changes, w.test u = w.zero) :
    changes.foldr (fun y x => w.plus x y) w.source ≠ w.origin := by
  have h : w.test (changes.foldr (fun y x => w.plus x y) w.source) = w.test w.source := by
    induction changes with
    | nil => rfl
    | cons c cs ih =>
      rw [List.foldr_cons, w.neutral _ c (each c (by simp))]
      exact ih (fun v hv => each v (List.mem_cons_of_mem c hv))
  intro e
  rw [e,w.mapped] at h
  exact w.nonzero h.symm

#print axioms residue
#print axioms exclusion
end Atiyah
