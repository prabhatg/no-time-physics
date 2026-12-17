import Std
namespace Signals
-- Unknown latency, no independent absolute arrival tag.
theorem delay (t a x : Int) : (t+x)+(a-x)=t+a := by omega
theorem phase (p l h : Int) : p*(l-h)+p*h=p*l := by
 rw [Int.mul_sub]; omega
theorem budget (n k m : Nat) (h : k ≤ n) : k*m+(n-k)*m=n*m := by
 rw [← Nat.add_mul,Nat.add_sub_of_le h]
#print axioms delay
#print axioms phase
#print axioms budget
end Signals
