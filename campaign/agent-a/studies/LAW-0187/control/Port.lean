import Std
namespace Port
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- polynomial identities in scaled integer components
theorem ward (x y z a b c : Int) :
 x*(y*c-z*b)+y*(z*a-x*c)+z*(x*b-y*a)=0 := by poly

theorem ledger (q p f df g w : Int) :
 p*(g*f-w*q)+w*q*p+g*q*df-g*(p*f+q*df)=0 := by poly

theorem square (b q : Int) :
 4*b*b+9*q*q-8*b*q = 4*(b-q)*(b-q)+5*q*q := by poly

theorem modes (x y w : Int) :
 (1+w)*(x+y)*(x+y)+(1-w)*(x-y)*(x-y) =
 2*(x*x+y*y+2*w*x*y) := by poly

theorem gap (a b t : Int) (h : 0 ≤ a) (k : 0 ≤ b)
    (l : a ≤ 1) (m : b ≤ 1) (e : t ≤ 2) :
    t ≤ 4-a-b := by omega

theorem pulse (self cross : Int)
 (h : self ≤ 9*2*2) (k : 6*30*30 ≤ cross) : self-cross < 0 := by omega

#print axioms ward
#print axioms ledger
#print axioms modes
end Port
