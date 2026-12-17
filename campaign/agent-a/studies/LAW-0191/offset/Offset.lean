import Std
namespace Offset
set_option maxHeartbeats 5000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem periodic (A B C D : Int)
    (h : A + 2*B = 3*C) (k : D = 2*(A-B)) :
    3*(A-C) = D := by omega

theorem delta (n a b c : Int) :
    3*(n+1)*c-((4*n+2)*b-n*a)
    = (n+1)*(3*c-b)-(b+n*(3*b-a)) := by poly

theorem ratioStep (a b c n : Int) :
    3*(n+1)*c*b-((4*n+2)*b-n*a)*b
    = b*(3*(n+1)*c-((4*n+2)*b-n*a)) := by poly

theorem seriesGap (a b u v : Int) :
    a+b-(a*u*v+b*u)=(1-u*v)*(a+b)-u*(1-v)*b := by poly

theorem products (x y : Int) :
    (1-x)*(1-y)=1-(x+y)+x*y := by poly

theorem poleIncrease (d x y : Int) :
    y*(d-x)-x*(d-y)=d*(y-x) := by poly

theorem lock (q b c : Int) :
    (24*q+c)-b=c-(b-24*q) := by omega

theorem rivals (b c d : Int) (h : b<c) (k : c<d) :
    0<c-b ∧ c-b<d-b := by omega

theorem collapse (r k : Nat) (h : r*r ≤ 23328*k)
    (e : Nat) (g : 23328*k < e*e) : r*r < e*e := by omega

theorem certified (x : Int) (lo : 633670164018 ≤ x) (hi : x ≤ 633670164612) :
    630000000000 < x ∧ x < 640000000000 := by omega
#print axioms seriesGap
#print axioms collapse
end Offset
