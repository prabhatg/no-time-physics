import Std
namespace B34
theorem erased_count (a b : Nat) : a*b=b*a := Nat.mul_comm a b
theorem distinct_two_stage_marks : (2:Nat)*3=3*2 ∧ (2:Nat)≠3 := by decide
end B34
