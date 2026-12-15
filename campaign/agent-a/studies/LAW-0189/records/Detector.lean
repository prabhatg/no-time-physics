import Std
namespace Detector

set_option maxHeartbeats 500000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Uniform phase average and sea-weighted average need not select the same winding.
theorem twist (x y s : Int) : (x-y+s=0 ↔ x+s=y) := by omega

theorem spectators (s : Int) : s≠0 → (∃ x y : Int, x≠y ∧ x-y+s=0) := by
  intro h
  exact ⟨0,s,by omega,by omega⟩

theorem shell (e f j : Int) : f+(j-(f-e))=e+j := by omega

theorem stationary (e f j t : Int) :
    (f+(j-(f-e)))*t-(e+j)*t=0 := by rw [shell]; omega

theorem orbit (p q a b : Int) :
  2*(p*a+q*b)-(p+q)*(a+b)=(p-q)*(a-b) := by poly

theorem mixture (a b x y : Int) :
  (a+b)*x-(a*x+b*y)=b*(x-y) := by poly

theorem signed (x y p q : Int) :
  (p*x+q*y)-(p+q)*y=p*(x-y) := by poly

theorem neutrality (a b c d : Int) :
   (a+1)-b+(c-1)-d=a-b+c-d ∧ a-(b-1)+c-(d+1)=a-b+c-d := by omega

theorem labels (s v lost reject mixed : Int) :
  (s+v)+(s-v)=2*s ∧
  2*(s+v)+2*(s-v)+4*(lost+reject+mixed)=4*(s+lost+reject+mixed) := by omega

#print axioms stationary
#print axioms spectators
#print axioms orbit
#print axioms mixture
end Detector
