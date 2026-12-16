import Std
namespace Samples

-- Positive local change of volume in rational units a/b, density b/a.
theorem cancel (a b v density : Nat) :
    (v*a)*(density*b) = (v*density)*(a*b) := by
  rw [←Nat.mul_assoc, Nat.mul_assoc v a, Nat.mul_comm a density,
      ←Nat.mul_assoc v density, Nat.mul_assoc]

-- Equal record inputs permit an identical simulation, including
-- an arbitrary shared random seed.
theorem coupling {Point Record Output Seed : Type}
    (read : List Point → Record) (infer : Record → Seed → Output)
    (f g : Seed → List Point) (eq : ∀ s, read (f s) = read (g s))
    (s : Seed) : infer (read (f s)) s = infer (read (g s)) s := by
  rw [eq]

-- Durations or lengths in common denominator units. No one reading
-- is accurate for both truth values. Applies realization by realization.
theorem reject (x y z : Nat) (pos : 0 < x) (gap : 5*x ≤ 4*y)
    (hit : 10*z ≤ 11*x) : 10*z < 9*y := by omega

-- Exact finite probability spaces by replicating rational weights.
theorem power (hits : List (Nat × Nat))
    (h : ∀ p ∈ hits, p.1 + p.2 ≤ 1) :
    (hits.map Prod.fst).sum + (hits.map Prod.snd).sum ≤ hits.length := by
  induction hits with
  | nil => simp
  | cons p l ih =>
    have q := h p (by simp)
    have w := ih (by intro r hr; exact h r (by simp [hr]))
    simp only [List.map_cons,List.sum_cons,List.length_cons]
    omega

#print axioms cancel
#print axioms coupling
#print axioms reject
#print axioms power
end Samples
