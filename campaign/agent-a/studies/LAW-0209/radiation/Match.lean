import Std
namespace Match
theorem common (l h x : Int) (a : l ≤ x) (b : x ≤ h) : l ≤ h := by omega
theorem hard (a b c : Int) (ha : a < b) (hc : 0 < c) :
    c*a < c*b := Int.mul_lt_mul_of_pos_left ha hc
theorem mismatch (a b c : Int) (d : a ≠ b) (hc : 0 < c) :
    c*a ≠ c*b := by
  intro h
  rcases Int.lt_or_gt_of_ne d with ab|ba
  · have := hard a b c ab hc
    omega
  · have := hard b a c ba hc
    omega
#print axioms common
#print axioms hard
#print axioms mismatch
end Match
