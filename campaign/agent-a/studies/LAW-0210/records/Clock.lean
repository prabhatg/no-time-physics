import Std
namespace Radar
theorem symmetric (t e r d δ : Int) (l : e=t-d-δ) (h : r=t+d+δ) :
    e+r=2*t := by omega
theorem asymmetric (t e r d f b : Int) (l : e=t-d-f) (h : r=t+d+b) :
    e+r-2*t=b-f := by omega
theorem hide (t d f b a : Int) :
    (t+a)-(d-a)- (f+2*a)=t-d-f ∧ (t+a)+(d-a)+b=t+d+b := by omega
theorem cost (n r : Nat) (h : r ≤ n) : 4*n+r ≤ 5*n := by omega
#print axioms symmetric
#print axioms asymmetric
#print axioms hide
#print axioms cost
end Radar
