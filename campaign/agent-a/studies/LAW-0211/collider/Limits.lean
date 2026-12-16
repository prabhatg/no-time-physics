import Std
namespace Collider
theorem signal (n d k : Nat) (h : n*d ≤ k) (x : Nat) (hx : k < x*d) :
    n < x := by
  apply Nat.lt_of_not_ge
  intro hn
  have : x*d ≤ n*d := Nat.mul_le_mul_right d hn
  omega

theorem omitted (total hidden observed cap lost floor : Nat)
    (h : total = hidden + observed) (m : hidden ≤ cap*lost) (p : floor ≤ total) :
    floor ≤ observed + cap*lost := by omega

theorem impossibleSplit (m n : Nat) (hm : m ≤ 54) (hn : n ≥ 40) :
    m < n+15 := by omega

#print axioms signal
#print axioms omitted
#print axioms impossibleSplit
end Collider
