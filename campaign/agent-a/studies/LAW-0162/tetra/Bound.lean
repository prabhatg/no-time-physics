import Std
namespace Tetra
theorem split (n r k u : Nat) (plus : (n=5 ∧ 1≤r) ∨ n=4)
   (codim : r+k=n) (quot : u≤k) : u ≤ 4 := by omega
theorem nulls (r n m : Nat) (b : r≤4) (h : n+r=13) (t : m+r=36) :
    9≤n ∧ 32≤m := by omega
theorem old (r n m : Nat) (c : r=2) (h : n+r=13) (t : m+r=36) :
    n=11 ∧ m=34 := by omega
theorem polystable (m : Int) (h : 1200 ≤ m) : 88 - m < 0 := by omega
theorem budget : 24 - 5*4 = 4 := by decide +kernel
theorem full (n r : Nat) (c : 13≤r) (t : n+r=36) (u : r≤13) :
    r=13 ∧ n=23 := by omega
#print axioms split
#print axioms nulls
#print axioms old
#print axioms polystable
#print axioms budget
#print axioms full
end Tetra
