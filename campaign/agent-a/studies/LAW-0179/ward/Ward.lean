import Std
namespace Ward
set_option maxHeartbeats 3000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
theorem gauss (q a k : Int) : (q+k)+(a-k)=q+a := by omega
theorem work (u v : Int) : (u+v)*(u+v)-u*u=v*v+2*u*v := by poly
theorem rival (a b l : Int) (h : a*l+b=0) : a*l*l+b*l=0 := by
  rw [← Int.add_mul,h,Int.zero_mul]
theorem ledger (h b v : Int) (z : h+b+v=0) : h = -b-v := by omega
theorem variance (e s b : Int) :
  s-2*b*e+b*b=(s-e*e)+(e-b)*(e-b) := by poly
theorem response (x y : Int) : 3*x-4*(x+y)= -(x+4*y) := by omega
theorem occupancy (n e : Int) (h : n<e) : n-e<0 := by omega
theorem unitary (m e : Int) (h : 0<e) : ¬ (∀ n : Int, n≤m → n+e≤m) := by
  intro k
  have w := k m (Int.le_refl _)
  omega
theorem screening (a k : Int) (h : 0<k) : a<a+k := by omega
#print axioms gauss
#print axioms work
#print axioms rival
#print axioms ledger
#print axioms variance
#print axioms response
#print axioms occupancy
#print axioms unitary
#print axioms screening
end Ward
