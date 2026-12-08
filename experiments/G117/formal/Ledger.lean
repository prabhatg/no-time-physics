import Std.Tactic

-- Equality of exact recorded gaps under a common clock-origin change.
theorem epoch_cancels (o a b : Int) : (o+b)-(o+a)=b-a := by omega
