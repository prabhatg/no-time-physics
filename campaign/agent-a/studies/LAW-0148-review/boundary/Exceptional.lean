import Std
namespace Charts
-- Auxiliary polynomial coordinates are cleared integer components.
-- The same rows can be applied to both parts of a rational complex coefficient.

-- The two transverse equations in B and the translated normal coordinate
-- after division by common nonzero factors.
theorem eliminate (b n q : Int)
    (h : -273*b + 222*n + 1614*q=0)
    (k : 37*b - 18*n - 116*q=0) :
    b = -q ∧ 2*n = -17*q := by omega

theorem shape (b n q : Int)
    (h : -273*b + 222*n + 1614*q=0)
    (k : 37*b - 18*n - 116*q=0) :
    -31*b + 24*n + 239*q = 66*q := by
  have e := eliminate b n q h k
  omega

theorem lost (b n q : Int)
    (h : -273*b + 222*n + 1614*q=0)
    (k : 37*b - 18*n - 116*q=0)
    (shapeRow : -31*b + 24*n + 239*q=0) :
    q=0 ∧ b=0 ∧ n=0 := by omega

-- With U=z^4 and V=p*z^2, these are the scaled derivative zP' and P.
theorem exceptional (U V z c : Int)
    (der : 4*U+4*V+54*z=0) :
    (U+2*V+54*z+c=0 ↔ c=U-27*z) := by omega

-- At a triple root z^2 P'' = 0 too.
theorem triple (U V z c : Int) (der : 4*U+4*V+54*z=0)
    (crit : U+2*V+54*z+c=0) (curv : 12*U+4*V=0) :
    4*U=27*z ∧ V= -3*U ∧ c= -3*U := by omega

-- Two double roots would give the square of a monic quadratic.
-- Its zero cubic coefficient forces its linear coefficient to vanish.
theorem nodouble (s q : Int) (cubic : 2*s=0) : 2*s*q≠54 := by
  have h : s=0 := by omega
  rw [h]
  simp
#print axioms eliminate
#print axioms shape
#print axioms lost
#print axioms exceptional
#print axioms triple
#print axioms nodouble
end Charts

namespace Obstruction
-- The three tested identities are divided by units of the xy-open set.
theorem exclusion {F : Type} [Mul F] [Zero F]
    (nz : ∀ a b : F, a ≠ 0 → b ≠ 0 → a*b ≠ 0)
    (r v : F) (allRowsZero : Prop)
    (mass : allRowsZero → r*v*v*v = 0)
    (atR : r = 0 → allRowsZero → v = 0)
    (atV : v = 0 → ¬ allRowsZero) :
    ¬ allRowsZero := by
  intro h
  have hv : v ≠ 0 := fun e => atV e h
  have hr : r ≠ 0 := fun e => hv (atR e h)
  exact nz _ _ (nz _ _ (nz _ _ hr hv) hv) hv (mass h)

theorem invariant {F : Type} [Add F] [Zero F]
    (neutral : ∀ a : F, a + 0 = a)
    (base third fourth fifth : F)
    (h3 : third = 0) (h4 : fourth = 0) (h5 : fifth = 0) :
    base + third + fourth + fifth = base := by
  rw [h3, h4, h5, neutral, neutral, neutral]

#print axioms exclusion
#print axioms invariant
end Obstruction
