import Std
namespace Prefix

-- For a fixed suffix, at most one prefix flux class can have zero action.
-- h is the size of that fibre and b a bound on the largest class.
theorem uniqueFlux (x y s : Int) (p : x+s=0) (q : y+s=0) : x=y := by omega
theorem cap (n h b e u : Nat) (a : h≤b)
    (_p : h≤n) : h*u+(n-h)*e ≤ b*u+n*e := by
  exact Nat.add_le_add (Nat.mul_le_mul_right u a) (Nat.mul_le_mul_right e (Nat.sub_le n h))
theorem boundedSum (l : List (Nat × Nat)) (b : Nat) (h : ∀ x ∈ l, x.2 ≤ b) :
    (l.map (fun x => x.1*x.2)).sum ≤ (l.map Prod.fst).sum*b := by
  induction l with
  | nil => simp
  | cons x t ih =>
    have u := h x (by simp)
    have v := ih (fun y k => h y (by simp [k]))
    simp only [List.map_cons,List.sum_cons,Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left _ u) v

theorem reject (obs upper goal : Int) (x : obs≤upper) (y : upper<goal) :
    obs≠goal := by omega
#print axioms cap
#print axioms boundedSum
end Prefix
