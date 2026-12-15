import Std
namespace Band
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.neg_mul, Int.mul_neg, Int.one_mul, Int.mul_one]
   all_goals try simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
theorem cubic (x u : Int) :
    x*x*x-u*x*x-4*x+2*u = x*(x*x-4)-u*(x*x-2) := by poly
theorem residue (x : Int) :
    (3*x*x-4)*(x*x-2)-2*x*x*(x*x-4) = (x*x-1)*(x*x-1)+7 := by poly
theorem boundary (y : Int) :
    y*(y-4)*(y-4)-12*(y-2)*(y-2)=y*y*y-20*y*y+64*y-48 := by poly
theorem spread (a b c : Int) :
    3*(a*a+b*b+c*c)-(a+b+c)*(a+b+c)=(a-b)*(a-b)+(a-c)*(a-c)+(b-c)*(b-c) := by poly
theorem flux (a b c : Int) : a*a+b*b+c*c-2*a*b=(a-b)*(a-b)+c*c := by poly
theorem color (d : Int) (anti : d= -d) : d=0 := by omega
theorem trace (t : Int) (anti : t+t=0) : t=0 := by omega
theorem support (a b c : Int) (share : a+b+c=4) (norm : a=1) : b+c=3 := by omega
#print axioms cubic
#print axioms residue
#print axioms boundary
#print axioms spread
#print axioms flux
#print axioms color
#print axioms trace
#print axioms support
end Band
