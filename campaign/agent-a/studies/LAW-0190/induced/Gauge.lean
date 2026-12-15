import Std
namespace Gauge
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem pathCancel (x a b y : Int) :
    (x-a)+(a-y)-((x-b)+(b-y)) = 0 := by omega

theorem curl (a b p q : Int) :
    (q*a-p*b)*(q*a-p*b)+(p*a+q*b)*(p*a+q*b)=(q*q+p*p)*(a*a+b*b) := by poly

theorem schur (a b c x y : Int) :
    c*(a*x*x+2*b*x*y+c*y*y)=(a*c-b*b)*x*x+(c*y+b*x)*(c*y+b*x) := by poly

theorem oneCell : (16*24:Nat)*(16*24)=147456 ∧
  2*1*2*1*8 ≤ 147456 ∧ 4*2*4*2*4 ≤ 147456 ∧ 8*6*8*6*2 ≤ 147456 := by decide

theorem minPaths :
  (4*24*124416 : Nat) = 81*147456 ∧
  (4*12*124416 : Nat) > 81*48*48 ∧
  (4*6*124416 : Nat) > 81*8*8 := by decide

theorem poisson (h a b c : Int) :
 (h+a)*(h-a) = h*h-a*a ∧
 (h+b+a)*(h+b-a) = h*h+2*h*b+b*b-a*a ∧
 (a+b+c)*(a+b+c)=(a+b)*(a+b)+2*(a+b)*c+c*c := by
  constructor
  · poly
  · constructor <;> poly

theorem axisWard (a b c : Int) (ha : a = 0) (hb : b + c = 0) :
 (a+b)*a + (b+c)*b = 0 := by rw [ha,hb]; simp

theorem same (e b k : Int) (h : e = b) : k+e = k+b := by omega

theorem split (e b k : Int) (h : e < b) : k+e < k+b := by omega

theorem chargeBracket (C S M : Int) :
  M*(C*C-1)+(C+2)*(S-M*C) = (C+2)*S-M*(1+2*C) := by poly

theorem chargeDerivative (C S M : Int) (h : C*C-S*S=1) :
  S*S+(C+2)*C-(1+2*C)-2*M*S=2*S*(S-M) := by
  simp only [Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_assoc]
  rw [Int.mul_comm M S]
  omega

#print axioms schur
#print axioms minPaths
end Gauge
