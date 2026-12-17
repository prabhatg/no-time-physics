import Std
namespace Paired
theorem uniqueBase (x y i j : Nat) (hi : i < 2) (hj : j < 2)
    (h : 2*x+i=2*y+j) : x=y ∧ i=j := by omega
theorem coverage (x n : Nat) (h : x < 2*n) :
    ∃ y i, y < n ∧ i < 2 ∧ 2*y+i=x := by
  exact ⟨x/2,x%2,by omega,by omega,by omega⟩
theorem shift (u v w z : Int) :
    (u+z - (v+z)) - (w+z - (v+z)) = u-w := by omega
theorem lapse (a b k : Int) (h : a=b) : k*(a-b)=0 := by simp [h]
#print axioms uniqueBase
#print axioms coverage
#print axioms shift
#print axioms lapse
end Paired
