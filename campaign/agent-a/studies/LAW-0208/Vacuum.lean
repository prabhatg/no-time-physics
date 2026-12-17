import Std
namespace Vacuum
theorem neutral (s d : Nat) (flat : 2+s=4*d) (newton : 4=s+2*d) :
    s=2 ∧ d=1 := by omega
theorem magnetic (k n : Nat) (h : 450+32+6*k=450+n) : n=32+6*k := by omega
theorem minimum (n : Nat) (h : n≤4 → False) : 5 ≤ n := by
  by_cases e : n ≤ 4
  · exact False.elim (h e)
  · omega
theorem twoProbe (a b c d : Int) (h : a-b=c-d) : a+d=b+c := by omega
#print axioms neutral
#print axioms magnetic
#print axioms minimum
#print axioms twoProbe
end Vacuum
