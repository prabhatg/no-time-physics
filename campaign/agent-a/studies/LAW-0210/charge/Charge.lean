import Std
namespace Charge
-- A model relation for permitted group choices with remaining charge and stress
-- represented by an arbitrary accounting state S. The zero filter does nothing.
def Path {X S : Type} (legal : X → Prop) (act : X → S → S) :
    Nat → S → S → Prop
  | 0, a, b => a=b
  | k+1, a, b => ∃ x, legal x ∧ Path legal act k (act x a) b

theorem pad {X S : Type} (legal : X → Prop) (act : X → S → S)
    (zero : X) (allowed : legal zero) (skip : ∀ a, act zero a=a)
    (k n : Nat) (hn : k≤n) (a b : S) (h : Path legal act k a b) :
    Path legal act n a b := by
  induction hn with
  | refl => exact h
  | step _ ih =>
    rw [Path]
    exact ⟨zero, allowed, by rw [skip];exact ih⟩

-- A maximal admissible mass floor is monotone in the number of optional groups.
theorem ceiling {X S M : Type} (legal : M → X → Prop) (act : X → S → S)
    (zero : X) (allowed : ∀ u, legal u zero) (skip : ∀ a, act zero a=a)
    (le : M → M → Prop) (k n : Nat) (hn : k≤n) (lo hi : M)
    (base target : S → Prop)
    (old : ∃ a b, base a ∧ target b ∧ Path (legal lo) act k a b)
    (cap : ∀ m a b, base a → target b → Path (legal m) act n a b → le m hi) :
    le lo hi := by
  obtain ⟨a,b,ha,hb,h⟩ := old
  exact cap lo a b ha hb (pad (legal lo) act zero (allowed lo) skip k n hn a b h)

-- Strict growth of an attained dual infimum with strictly positive group surplus.
theorem strict_aux {M G : Type} (less : M → M → Prop) (le : M → M → Prop)
    (chain : ∀ a b c, le a b → less b c → less a c)
    (D : Nat → G → M) (k : Nat) (positive : ∀ g, less (D k g) (D (k+1) g))
    (x y : G) (hx : ∀ g, le (D k x) (D k g)) :
    less (D k x) (D (k+1) y) :=
  chain _ _ _ (hx y) (positive y)

theorem deficit (req wealth band : Nat) (bound : req ≤ wealth+band) :
    req-wealth ≤ band := by omega
#print axioms pad
#print axioms ceiling
#print axioms strict_aux
#print axioms deficit
end Charge
