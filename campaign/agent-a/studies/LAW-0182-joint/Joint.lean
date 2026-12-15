import Std
namespace Joint
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- y = cosh(E). 18*(y−5/3)^2 in terms of T_2, T_1 and T_0.
theorem polynomial (y : Int) :
   2*(3*y-5)*(3*y-5) = 9*(2*y*y-1)-60*y+59 := by poly
theorem nonnegative (y : Int) : 0 ≤ 9*(2*y*y-1)-60*y+59 := by
  rw [← polynomial]
  rw [Int.mul_assoc]
  apply Int.mul_nonneg (by decide)
  rcases Int.le_total 0 (3*y-5) with h|h
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
theorem stride (x y a b : Int) :
 (a+b)*(a*(2*x*x-1)+b*(2*y*y-1)+(a+b))-2*(a*x+b*y)*(a*x+b*y)
 =2*a*b*(x-y)*(x-y) := by poly
theorem congruence (a b c r : Int) :
 a*(c-2*r*b+r*r*a)-(b-r*a)*(b-r*a)=a*c-b*b := by poly
theorem rank (a b x y : Int) :
 a*a*x*x+2*a*b*x*y+b*b*y*y=(a*x+b*y)*(a*x+b*y) := by poly
theorem reflection (a d h : Int) :
  (a+d)+(-d)=a ∧ (h+d)-h=d := by omega
theorem odd (o l r : Int) : o*l+(-o)*r=o*(l-r) := by poly
theorem endpoint (c s a b : Int) (h : s*s=1-c*c) :
 s*(b-(c*b-s*a))=(1-c)*(a+(c*a+s*b)) := by
  rw [show s*(b-(c*b-s*a))=s*(b-c*b)+(s*s)*a by poly,h]
  poly
theorem normalCone (x y : Int) :
    (x+y)*(x+y)-(x-y)*(x-y)=4*x*y := by poly
theorem selector (p v : Int) : p*(1+v)+p*(1-v)=2*p := by poly
theorem invisibleShift (x y z : Int) : (x+z)-(y+z)=x-y := by omega
theorem shear (x y : Int) :
   (x+y)*(x+y)+(x-y)*(x-y)=2*(x*x+y*y) := by poly
theorem evenTwist (a b c t : Int) :
 (a+b*t+c*t*t)+(a-b*t+c*t*t)-2*a=2*c*t*t := by poly
theorem geometric (r z : Int) (h : z=1+r*r*z) : (1-r*r)*z=1 := by
  rw [Int.sub_mul,Int.one_mul]
  omega
theorem lagZero (f e a b : Int) :
   (a+b*(1-f))*(1+f)*e=(a*(1+f)+b*(1-f*f))*e := by poly
#print axioms polynomial
#print axioms nonnegative
#print axioms stride
#print axioms congruence
#print axioms rank
#print axioms reflection
#print axioms odd
#print axioms endpoint
#print axioms normalCone
#print axioms selector
#print axioms invisibleShift
#print axioms shear
#print axioms evenTwist
#print axioms geometric
#print axioms lagZero
