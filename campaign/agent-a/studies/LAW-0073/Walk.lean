import Lean

namespace Law0073

-- The mixer is (2*ones−3*identity)/3. Contractions of distinct rows vanish.
theorem equal_norm_rows_and_orthogonal :
    ((-1 : Int)*(-1)+2*2+2*2 = 9) ∧ ((-1 : Int)*2+2*(-1)+2*2 = 0) ∧
    ((-1 : Int)+2+2 = 3) := by decide

theorem one_link_layer_preserves_cone (site step next : Nat)
    (initial : site ≤ step) (reach : next ≤ site+1) : next ≤ step+1 := by omega

end Law0073
