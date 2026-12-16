import Std

-- Matrix elements in a common integer scale, real and imaginary separately.
theorem odd_absent (a : Int) (h : a = -a) : a = 0 := by omega

theorem one_photon_odd (x y : Int) (h : x = -y) : x - y = 2*x := by omega

theorem common_shift (r s b d k : Int) (p : r+b*k = 0) (q : s+d*k = 0) :
    r*d=s*b := by
  have pr : r=-(b*k) := by omega
  have ps : s=-(d*k) := by omega
  rw [pr, ps, Int.neg_mul, Int.neg_mul, Int.mul_right_comm b k d, Int.mul_right_comm d k b, Int.mul_comm d b]

#print axioms odd_absent
#print axioms one_photon_odd
#print axioms common_shift
