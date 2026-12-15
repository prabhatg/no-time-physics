import Std
namespace Induction
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem momentSlack (u v : Int) :
    9*(u+v)*(u+v)+9*(u+v) -
      (9*u*u+9*u+14*u*v+9*v+9*v*v)=4*u*v := by poly
theorem overlap (j : Int) (bound : j ≤ 5) : 64-10*j-2 ≥ 12 := by omega
theorem shellBalance (a : Int) :
    3*(-4-a)+4+4*a = a-8 := by omega
theorem projection (a : Int) : 2*a-12-2*a = -12 := by omega
theorem conflict (a : Int) (suff : a>16) (bill : a ≤ 8) : False := by omega
theorem coefficient (q n : Int) : 12*q-492*n=12*(q-41*n) := by omega
theorem anomalyPair (y : Int) : y+(-y)=0 ∧ y*y*y+(-y)*(-y)*(-y)=0 := by
  constructor
  · omega
  · poly
theorem replicated (n : Int) (w : 75 ≤ 49*n-48) (u : 49*n-48 ≤ 76) :
    False := by omega
#print axioms momentSlack
#print axioms overlap
#print axioms shellBalance
#print axioms projection
#print axioms conflict
#print axioms coefficient
#print axioms anomalyPair
#print axioms replicated
end Induction
