import Std
-- Cleared common scales. Left and right mass eigenvalues x,y.
theorem bracket (x y j : Int) (h : x=y) : j*x-y*j = 0 := by
  subst x
  rw [Int.mul_comm j y]
  omega

theorem transition (x y j : Int) (h : x ≠ y) (k : j ≠ 0) : j*x-y*j ≠ 0 := by
  rw [Int.mul_comm y j, ← Int.mul_sub]
  intro hz
  rcases Int.mul_eq_zero.mp hz with a|a
  · contradiction
  · omega

theorem stress_cancel (f v c m : Int) (h : f+v+c=m) :
    (m-f)-v-c=0 := by omega

#print axioms bracket
#print axioms transition
#print axioms stress_cancel
