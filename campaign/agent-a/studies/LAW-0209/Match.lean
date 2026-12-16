import Std
namespace Boundary
-- Cleared finite moment inequalities. The weights may have any common denominator.
theorem integrate (lo hi : Nat) (xs : List (Nat × Nat))
    (h : ∀ a ∈ xs, lo*a.1 ≤ a.2 ∧ a.2 ≤ hi*a.1) :
    lo*(xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum ∧
    (xs.map Prod.snd).sum ≤ hi*(xs.map Prod.fst).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have e := h x (by simp)
    have f := ih (fun a ha => h a (by simp [ha]))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact ⟨Nat.add_le_add e.1 f.1, Nat.add_le_add e.2 f.2⟩
theorem transfer (g b x z : Int) (h : b+g*x=z) : z-b=g*x := by omega
theorem norm (external internal total : Nat) (h : total=external+internal)
    (pos : internal>0) : external<total := by omega
theorem poleMass (mass binding pair : Int) (h : pair+binding=2*mass) :
    pair=2*mass-binding := by omega
theorem twoSided (a b k : Int) (ha : a<k) (hb : k<b) : a≠b := by omega
theorem threshold (p q : Nat) (h : 100*p ≤ 101*q) : 100*(p-q) ≤ q := by omega
theorem momentumSplit (a b c d e f : Int)
    (lo : a+b ≤ c) (hi : d+e ≤ f) : a+d+(b+e) ≤ c+f := by omega
theorem residual (v err floor : Int) (he : err≥0) (h : v-err>floor) :
    v>floor := by omega
theorem packet (a b : Nat) (pos : 0<a) (ha : 2*b≤a) : b<a := by omega
theorem paired (a b c : Int) (h : a-b=c) : a-(b+c)=0 := by omega
#print axioms integrate
#print axioms threshold
#print axioms residual
end Boundary
