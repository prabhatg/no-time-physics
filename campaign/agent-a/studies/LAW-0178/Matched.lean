import Std
namespace Matched
set_option maxHeartbeats 4000000
macro "expandPoly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
-- Cleared algebra only. Kinetic and magnetic coefficients enter separately.
theorem normFactor (a b c : Int) :
  (a-c)*(a-c)+b*b+(1-c*c)=a*a+b*b-2*c*a+1 := by expandPoly
theorem inverse (a b c : Int)
    (re : 1-2*c*a+a*a-b*b=0) (im : 2*b*(a-c)=0) :
    b=0 ∨ a*a+b*b=1 := by
  rcases Int.mul_eq_zero.mp im with e | e
  · left; omega
  · have h : a=c := by omega
    subst c
    simp only [Int.mul_assoc] at re
    omega
theorem step (N t x p : Int) :
    N*(x-4*t*x)+2*p=N*x+2*(p-2*N*t*x) := by expandPoly
theorem bound (m i : Int) (h : 4*i < 3*m) :
    2*i-3*m < -2*i := by omega
theorem shared (x y : Int) : (x+y)*(x+y)-(x-y)*(x-y)=4*x*y := by expandPoly
theorem branch (x y : Int) : (x+y)*(x+y)+(x-y)*(x-y)=2*(x*x+y*y) := by expandPoly
theorem repeated (n u : Nat) (h : 1<n) (p : 0<u) : u < n*u := by
  simpa using Nat.mul_lt_mul_of_pos_right h p
theorem flux (q j a b : Int) (d : q=a+b) : q+j=(a+j)+b := by omega
theorem budget (t a b e : Int) (close : a+b=t) : (a+e)+(b-e)=t := by omega
theorem stress (a b t u : Int) (same : a+t=b+u) : a-b=u-t := by omega
theorem replicated (n q r : Int) : n*(q*r)=q*(n*r) := by expandPoly
theorem weight (p q : Int) (h : q=2*p) : q*q=4*p*p := by rw [h]; expandPoly
#print axioms normFactor
#print axioms inverse
#print axioms step
#print axioms bound
#print axioms shared
#print axioms branch
#print axioms repeated
#print axioms flux
#print axioms budget
#print axioms stress
#print axioms replicated
#print axioms weight
end Matched
