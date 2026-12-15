import Std
namespace Film
set_option maxHeartbeats 4000000
-- Polynomial normalization tactic reused from LAW-0181 Face.lean.
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem next (a b x y z : Int) (h : z=a*y-b*x) :
    (a*z-b*y)*y-z*z=b*(z*x-y*y) := by
  rw [h]
  poly

theorem gap (f : Nat → Int) (a b : Int)
    (h : ∀ n, f (n+2)=a*f (n+1)-b*f n) (n : Nat) :
    f (n+2)*f n-f (n+1)*f (n+1)=b^n*(f 2*f 0-f 1*f 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [h (n+1), next a b (f n) (f (n+1)) (f (n+2)) (h n), ih, Int.pow_succ]
    rw [Int.mul_left_comm, Int.mul_assoc]

theorem fermionSeed (u s : Int) :
    ((u+s+1)*(u+s)-u)*1-(u+s)*(u+s)=s := by poly

theorem photonSeed (a : Int) : (a*1-0)*0-1*1 = -1 := by omega

theorem wall (a b w x y z : Int) :
    x+a*(w-1)+b-2*(y+a*w+b)+(z+a*(w+1)+b)=x-2*y+z := by poly

theorem balance (f d p b l r h q : Int)
    (hf : f=l-r) (hd : d=r-h) (hp : p=h-q) (hb : b=q-l) :
    f+d+p+b=0 := by omega

#print axioms gap
#print axioms fermionSeed
#print axioms photonSeed
#print axioms wall
#print axioms balance
end Film
