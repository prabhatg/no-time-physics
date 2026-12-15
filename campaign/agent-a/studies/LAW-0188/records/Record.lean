import Std

namespace PathAudit
set_option maxHeartbeats 400000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- incoming minus outgoing minus charge on each endpoint
theorem gauss (k q a b : Int) :
   -(k+q)-(a-q)= -k-a ∧ k+q-(b+q)=k-b := by omega

theorem energy (k q j : Int) :
    (k+q)*(k+q)+(j-(2*q*k+q*q))=k*k+j := by poly

theorem compatible (u v q : Int) :
   (u+q=v ∧ -u= -v+q) ↔ v=u+q := by omega

theorem cancellation (u v q x y : Int) (h : v=u+q) :
    (u+q)*x-u*y=v*x+(-v+q)*y := by subst v; poly

theorem decode (first tag k : Int) (h : first=k+tag) :
    k-(first-tag)=0 := by omega

theorem totalShell (k q a b x y : Int)
    (h : x-a*(2*q*k+q*q)=y+b*(2*q*k+q*q)) :
    x+(a+b)*k*k=y+(a+b)*(k+q)*(k+q) := by
  have h1 : x-y=(a+b)*(2*q*k+q*q) := by rw [Int.add_mul]; omega
  have h2 : (a+b)*(2*q*k+q*q)=(a+b)*(k+q)*(k+q)-(a+b)*k*k := by poly
  omega

theorem rectangular (k len x y : Int) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h₁ : x < len) (h₂ : y < len)
    (h : x-y=len*(2*k+1)) : False := by
  have hl : 0 < len := by omega
  by_cases hk : 0 ≤ k
  · have m := Int.mul_nonneg (show 0 ≤ len by omega) (show 0 ≤ 2*k by omega)
    rw [Int.mul_add,Int.mul_one] at h
    omega
  · have m := Int.mul_nonneg (show 0 ≤ len by omega) (show 0 ≤ -(2*k+1)-1 by omega)
    rw [Int.mul_sub, Int.mul_neg, Int.mul_one] at m
    omega

theorem even (k : Int) : 4*k+4=0 ↔ k= -1 := by omega

theorem tag (g m lost : Int) :
  (g+m)+(g-m)=2*g ∧ 2*(g+m)+2*(g-m)+4*lost=4*(g+lost) := by omega

theorem telescope (x y z : Int) : (y-x)+(z-y)=z-x := by omega

#print axioms gauss
#print axioms energy
#print axioms cancellation
#print axioms totalShell
#print axioms rectangular
end PathAudit

namespace BatteryAudit

theorem oddGap (k n : Int) : 2*k+(2*n+1) ≤ -1 ∨ 2*k+(2*n+1) ≥ 1 := by omega

theorem commutatorEntry (x y w v : Int) (h : (x-y)*w=v) :
    x*w-w*y=v := by rw [Int.sub_mul] at h; rw [Int.mul_comm w y]; exact h

theorem partialShift (k j r k' j' r' q : Int)
    (sameFlux : k+q=k'+q) (sameLevel : j-r=j'-r') (sameStep : k=k' → r=r') :
    k=k' ∧ j=j' := by
  have h : k=k' := by omega
  have := sameStep h
  omega

#print axioms oddGap
#print axioms partialShift
end BatteryAudit
