import Std

theorem shell_unique (d v a b : Int) (p : d ≠ 0) (h : d*a = v) (k : d*b = v) :
    a=b := by
  have e : d*(a-b) = 0 := by rw [Int.mul_sub]; omega
  rcases Int.mul_eq_zero.mp e with h'|h'
  · contradiction
  · omega

theorem equal_shell (u v a : Int) (h : u = v+0*a) : u = v := by
  simpa using h

theorem even_trace (a b x y : Int) (h : a+b=x+y) (k : a=x) : b=y := by omega

#print axioms shell_unique
#print axioms even_trace
