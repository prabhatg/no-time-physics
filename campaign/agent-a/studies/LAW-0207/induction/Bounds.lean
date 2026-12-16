import Std
namespace Bounds
-- Variables are integers in common positive units after clearing denominators.
theorem transfer (soft hard allowance cap : Int)
    (loss : soft-hard ≤ allowance) (stress : hard ≤ cap) :
    soft ≤ cap+allowance := by omega

theorem bills (n charge scalar dirac : Int)
    (h : scalar=2*n) (f : dirac=n) (q : charge>0) :
    scalar-2*dirac=0 ∧ -scalar+2*dirac=0 ∧
    2*scalar+2*dirac-3*scalar=0 ∧ 75+charge>75 := by omega

theorem split (r a b : Int) (p : 0<r) (d : a≠b) :
    r*a≠r*b := by
  intro h
  have ha : r*(a-b)=0 := by rw [Int.mul_sub,h]; omega
  rcases Int.mul_eq_zero.mp ha with q|q <;> omega

theorem boundSum (cost surplus : List Int) (u v w : Int)
    (h : u≤cost.sum+surplus.sum) (i : cost.sum≤v) (j : surplus.sum≤w) :
    u ≤ v+w := by omega
#print axioms transfer
#print axioms bills
#print axioms split
#print axioms boundSum
end Bounds
