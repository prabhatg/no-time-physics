import Std.Tactic
/-- A pair of distinct winding lifts needs at least one circuit in total. -/
theorem winding_word_length (L a b u v : Int)
    (ua : -a ≤ u) (au : u ≤ a) (vb : -b ≤ v) (bv : v ≤ b)
    (w : L ≤ u-v ∨ L ≤ v-u) : L ≤ a+b := by omega
