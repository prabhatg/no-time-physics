import Std
namespace Flat154
-- The 41,54 boundaries of {1,3} and {1,3,4}.
theorem forced (n b e g f h j : Nat)
    (cut13 : g = n + b + e + f)
    (cut134 : j = n + b + f + h) :
    n ≤ g ∧ n ≤ j := by omega

-- A unit minor gives a left inverse on the image of a pair.
theorem localIdeal {R : Type} [Zero R] [Mul R] [Add R]
    (dot : R → R → R → R → R)
    (d0 : ∀ c d : R, dot c d 0 0 = 0)
    (f g : R → R → R) (p q r s x y u : R)
    (inv1 : ∀ a b, dot p q (f a b) (g a b) = a)
    (inv2 : ∀ a b, dot r s (f a b) (g a b) = b)
    (F : f (u*x) (u*y) = 0)
    (G : g (u*x) (u*y) = 0) :
    u*x = 0 ∧ u*y = 0 := by
  have t := inv1 (u*x) (u*y)
  have w := inv2 (u*x) (u*y)
  rw [F, G, d0] at t w
  exact ⟨t.symm, w.symm⟩

-- Even over the nonreduced local ring, every linear combination vanishes.
theorem vanishing {R : Type} [Zero R] [Mul R] [Add R]
    (m : ∀ a : R, a*0 = 0) (z : (0:R)+0=0)
    (x y u a b : R) (h : u*x=0 ∧ u*y=0) :
    a*(u*x) + b*(u*y) = 0 := by
  rw [h.1, h.2, m, m, z]

#print axioms forced
#print axioms localIdeal
#print axioms vanishing
end Flat154
