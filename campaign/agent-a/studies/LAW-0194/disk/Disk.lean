import Std
namespace Disk194

-- Hyperedges indexed in chain order. Their supports are switch sites.
def Short {V : Type} (hit : Nat → V → Prop) :=
  ∀ i j z, hit i z → hit j z → j ≤ i+1

theorem uniqueMark {V : Type} (hit : Nat → V → Prop) (hs : Short hit)
    {i j : Nat} {x y : V} (a : hit i x) (b : hit (i+1) x)
    (c : hit j y) (d : hit (j+1) y) (e : x=y) : i=j := by
  subst y
  have u := hs _ _ _ a d
  have v := hs _ _ _ c b
  omega

theorem markVisitors {V : Type} (hit : Nat → V → Prop) (hs : Short hit)
    {i j : Nat} {z : V} (a : hit i z) (b : hit (i+1) z)
    (c : hit j z) : j=i ∨ j=i+1 := by
  have u := hs _ _ _ a c
  have v := hs _ _ _ c b
  omega

theorem oddDisjoint {V : Type} (hit : Nat → V → Prop) (hs : Short hit)
    {i j : Nat} {z : V} (a : hit (2*i+1) z) (b : hit (2*j+1) z) :
    i=j := by
  have u := hs _ _ _ a b
  have v := hs _ _ _ b a
  omega

-- Each odd-indexed activated loop pays A=(1+α) after conditioning.
-- Its even neighbor pays B=2. All factors have a common denominator.
theorem alternate (A B T : Nat) (single : A ≤ T) (pair : A*B ≤ T*T)
    (n : Nat) : (A*B)^(n/2) * A^(n%2) ≤ T^n := by
  have pa : (A*B)^(n/2) ≤ (T*T)^(n/2) := Nat.pow_le_pow_left pair _
  have pb : A^(n%2) ≤ T^(n%2) := Nat.pow_le_pow_left single _
  refine Nat.le_trans (Nat.mul_le_mul pa pb) ?_
  rw [← Nat.pow_two, ← Nat.pow_mul, ← Nat.pow_add]
  exact Nat.le_of_eq (congrArg (fun k => T^k) (show 2*(n/2)+n%2=n by omega))

-- Half-turn kills a real or imaginary component of a solitary charge-1
-- insertion under a half-turn invariant marginal, in common units.
theorem solitary (f : Int → Int) (rot : Int → Int) (xs : List Int)
    (anti : ∀ x, f (rot x) = -f x)
    (same : (xs.map (fun x => f (rot x))).sum = (xs.map f).sum) :
    (xs.map f).sum = 0 := by
  have neg : (xs.map (fun x => f (rot x))).sum = -(xs.map f).sum := by
    clear same
    induction xs with
    | nil => simp
    | cons a ys ih =>
      simp only [List.map_cons,List.sum_cons,ih,anti a]
      omega
  omega

-- Product induction for the central return after clearing denominators.
theorem returnStep (j a b den : Nat)
    (previous : 2*j*a ≤ den)
    (ratio : (j+1)*b ≤ j*a) :
    2*(j+1)*b ≤ den := by
  rw [Nat.mul_assoc] at previous ⊢
  omega

#print axioms uniqueMark
#print axioms markVisitors
#print axioms oddDisjoint
#print axioms alternate
#print axioms solitary
#print axioms returnStep
end Disk194
