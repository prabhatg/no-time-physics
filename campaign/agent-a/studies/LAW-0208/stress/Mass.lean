import Std

theorem balanced (kin potential B : Int) (h : kin = B)
    (p : potential = -2*B) : kin+potential = -B ∧ 2*kin+potential = 0 := by omega

theorem normalized (R d u m : Int) (h : R*d = u) : R*(d*m)=u*m := by
  rw [← Int.mul_assoc, h]
#print axioms balanced
#print axioms normalized
