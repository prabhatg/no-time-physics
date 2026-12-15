import Std

namespace FilterReview
theorem two (a : Int) : 2*a = a+a := by omega
theorem three (a : Int) : 3*a = a+a+a := by omega
theorem four (a : Int) : 4*a = a+a+a+a := by omega
-- Equalities after clearing normalizations. Arbitrary integer axes.
theorem circles (a b : Int) :
    (a*a-b*b+2*(a*b))*(a*a-b*b+2*(a*b)) +
    (a*a-b*b-2*(a*b))*(a*a-b*b-2*(a*b)) =
    2*((a*a+b*b)*(a*a+b*b)) := by
  simp only [two,three,four]
  simp only [two,three,four,Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,
    Int.mul_left_comm,Int.mul_comm]
  omega

theorem missing (a b : Int) :
    a*a+b*b - 2*(a*b) = (a-b)*(a-b) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm b a]
  omega

-- Statement independent of the number of momenta.
theorem loss (p m : Int) (h : p ≠ m) : 2*(p*m) < p*p+m*m := by
  have t : 0 < (p-m)*(p-m) := by
    by_cases q : p<m
    · have r := Int.mul_pos (show 0<m-p by omega) (show 0<m-p by omega)
      rw [←Int.neg_sub m p, Int.neg_mul_neg]
      exact r
    · exact Int.mul_pos (by omega) (by omega)
  rw [←missing] at t
  omega

-- A gauge gradient has zero curl around an oriented elementary face.
theorem curl (x y z w : Int) :
    (y-x)+(z-y)-(z-w)-(w-x) = 0 := by omega

theorem factor (x y : Int) :
    (x+y)*(x*x*x+y*y*y)-4*(x*x*(y*y)) =
    (x-y)*(x-y)*(x*x+3*(x*y)+y*y) := by
  simp only [two,three,four]
  simp only [two,three,four,Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc,
    Int.mul_left_comm,Int.mul_comm]
  omega

-- All-frequency Hessian identity in a polarization including
-- longitudinal and transverse components.
theorem block (a b c d p n s : Int)
    (mix : c+d=0) (norm : p*p+n*n=2*(s*s)) :
    (a*s*s+b*p*p+(c+d)*s*p) + (a*s*s+b*n*n+(c+d)*s*n) =
      2*(a+b)*s*s := by
  rw [mix,two]
  have h := congrArg (fun z => b*z) norm
  simp only [two] at h
  simp only [two,Int.zero_mul,Int.add_zero,Int.add_mul,Int.mul_add,
    Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] at h ⊢
  omega

#print axioms circles
#print axioms missing
#print axioms loss
#print axioms curl
#print axioms factor
#print axioms block
end FilterReview
