import Std
namespace Lower
-- A decision event that the estimator accepted the lower of
-- two nonoverlapping truth bands. Weights scaled by a common m.
theorem distinguish (a b m : Nat) (one : 10*a ≥ 9*m) (two : 10*b ≤ m) :
    5*a ≥ 5*b + 4*m := by omega
theorem separate (x z : Nat) (h : 0 < x) (lo : 10*z ≤ 11*x) : 40*z < 45*x := by omega
theorem incompatible (a b m : Nat) (s : a+b ≤ m) :
    2*a ≤ m ∨ 2*b ≤ m := by omega
-- Arbitrary number of signed offsets can be hidden in phase.
theorem hide (p l a : Int) : p*(l-a)+p*a=p*l := by
  rw [Int.mul_sub]
  omega
#print axioms distinguish
#print axioms separate
#print axioms incompatible
#print axioms hide
end Lower
