import Std

namespace Neutral

-- Signed coordinates after clearing denominators.
theorem normalVelocity (z : Int) (row : -2*z = 0) : z = 0 := by omega

-- r² is the product of the squared dual norms, c is the absolute
-- dual pairing. Here both are scaled to common integer units (r,c).
theorem pairPositive (r c : Int) (hr : 0 ≤ r) (hc : 0 ≤ c)
    (independent : c*c < r*r) : 0 < r-c ∧ r-c ≤ r+c := by
  have h : c < r := by
    apply Int.lt_of_not_ge
    intro he
    have bad := Int.mul_le_mul he he hr hc
    omega
  omega

theorem degeneracy (r c : Int) : (r+c = r-c ↔ c = 0) := by omega

-- k=n/d>0. The positive denominators in (5+4/k)/11 and 5/4
-- have been cleared before this comparison.
theorem reversal (n d : Int) : 4*(5*n+4*d) > 5*(11*n) ↔ 35*n < 16*d := by omega
theorem tie (n d : Int) : 4*(5*n+4*d) = 5*(11*n) ↔ 35*n = 16*d := by omega

theorem witnesses :
    4*(5*1+4*1) < 5*(11*1) ∧
    4*(5*1+4*4) > 5*(11*1) ∧
    4*(5*16+4*35) = 5*(11*16) := by decide

#print axioms normalVelocity
#print axioms pairPositive
#print axioms degeneracy
#print axioms reversal
#print axioms tie
#print axioms witnesses
end Neutral

namespace Wilson

def second (i j k : Fin 3) : Nat :=
  (i.val*j.val + i.val*k.val + j.val*k.val) % 3

theorem classify :
    ∀ i j k : Fin 3, (i.val + j.val + k.val) % 3 = 0 →
      second i j k = (if i = j ∧ j = k then 0 else 2) := by decide

-- Abstract additive law on the 3-torsion subgroup. If the pairing
-- with the square vanishes separately, the converse need not hold.
theorem triple {A B : Type} [Add A] [Zero A] [Add B] [Zero B] (x : A) (h : x + x + x = 0)
    (f : A → B) (add : ∀ a b, f (a+b) = f a + f b) (zero : f 0 = 0) :
    f x + f x + f x = 0 := by
  rw [← add, ← add, h, zero]

#print axioms classify
#print axioms triple
end Wilson

namespace Neutral

-- In basis 1, ω with ω² = -1-ω, multiplication by ω maps
-- (x,y) to (-y,x-y), and multiplication by ω² to (y-x,-x).
-- These checks concern integer-scaled pairs.
theorem orthogonal (x y : Int)
    (fixed : (x = -y ∧ y = x-y) ∨ (x = y-x ∧ y = -x)) :
    x = 0 ∧ y = 0 := by omega

#print axioms orthogonal
end Neutral
