import Std
namespace Color
theorem screening (d s : Nat) : (0:Int) - (4*d+s:Nat) ≤ 0 := by omega
theorem crossing (d s : Nat) (h : 4*d+s<66) : 0 < (66:Int)-(4*d+s:Nat) := by omega
theorem obstruction (uv ir slope log : Int)
    (a : slope>0) (b : log>0) (c : uv=ir+slope*log) (d : ir≥0) : uv>0 := by
  have := Int.mul_pos a b
  omega
theorem cut (n : Nat) (h : n≤4) : n<6 := by omega
theorem mirrorMod (n : Nat) : (13*n+5+5)%13=10 ∧ (13*n+5-5)%13=0 := by omega
theorem interaction (x y z : Int) (h : x-y=z) (ne : x≠y) : z≠0 := by omega
theorem lowerMass (i o w : Nat) (h : i+o=w) (p : 2*o<w) : w<2*i := by omega
-- If A^n=0 and A v = v, iteration forces v=0.
theorem nilEigen {V : Type} (A : V → V) (v zero : V)
    (fixed : A v = v) (n : Nat) (h : Nat.repeat A n v = zero) : v=zero := by
  have k (m : Nat) : Nat.repeat A m v = v := by
    induction m with
    | zero => rfl
    | succ j ih => simp [Nat.repeat, fixed, ih]
  exact (k n).symm.trans h
#print axioms screening
#print axioms crossing
#print axioms obstruction
#print axioms cut
#print axioms mirrorMod
#print axioms interaction
#print axioms lowerMass
#print axioms nilEigen
end Color
