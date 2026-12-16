import Std
theorem null_direction (bright bath : Int) (h : bath=bright) :
    (bath-bright)*(bath-bright)=0 := by
  rw [h]; simp

-- Hilbert contraction after clearing a common denominator
theorem wave (q r a m d e : Int) (h : q*a+m=e) (k : r*a+m=d) :
    (r-q)*a=d-e := by rw [Int.sub_mul]; omega

theorem loop (d g : Int) : (g*d)*(g*d)=d*(g*g*d) := by
  rw [Int.mul_assoc, ←Int.mul_assoc d, Int.mul_comm d g]
  ac_rfl

theorem no_third (a b x y z : Int)
    (h : 4*x=4*a+b) (k : y=a+b) (g : z=a+4*b) :
    z=5*y-4*x := by omega
#print axioms wave
#print axioms loop
#print axioms no_third
