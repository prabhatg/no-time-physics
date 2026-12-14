import Std
namespace First

-- T is the no-record map on effects. E is a signed residual effect,
-- already cleared of the target ratio's denominator.
theorem allStates {Effect : Type} [Zero Effect] [Add Effect]
    (T : Effect → Effect) (mapsZero : T 0 = 0)
    (unique : ∀ X, X = T X → X = 0)
    (addZero : ∀ X : Effect, X + 0 = X)
    (zeroAdd : ∀ X : Effect, 0 + X = X)
    (E A : Effect) (first : E = A + T E) :
    E = 0 ↔ A = 0 := by
  constructor
  · intro e
    rw [e, mapsZero, addZero] at first
    exact first.symm
  · intro a
    rw [a, zeroAdd] at first
    exact unique E first

-- Hermitian two-state effect, represented by four integer numerators
-- after a common rational denominator. Coordinates are 00, 11, Re01, Im01.
theorem matrixResidual (x y re im a b c d : Int)
    (e1 : 16*x = 16*a + 9*y) (e2 : 4*y = 4*b + x)
    (e3 : 8*re = 8*c + 3*re) (e4 : 8*im = 8*d - 3*im) :
    (x=0 ∧ y=0 ∧ re=0 ∧ im=0) ↔ (a=0 ∧ b=0 ∧ c=0 ∧ d=0) := by
  omega

-- An arbitrary hidden state is tested on the two basis states and
-- equal real and imaginary superpositions. All responses are scaled.
theorem fourProbes (x y re im : Int) (a : x=0) (b : y=0)
    (c : x+y+2*re=0) (d : x+y-2*im=0) :
    x=0 ∧ y=0 ∧ re=0 ∧ im=0 := by omega

-- Equality in the mixed probe is insufficient, even with the same N.
theorem mixedRival :
    ∃ x y : Int, x+y=12 ∧ x ≠ y ∧
      0 ≤ 16*x-9*y ∧ 16*x-9*y ≤ 7*22 ∧
      0 ≤ 4*y-x ∧ 4*y-x ≤ 3*22 := by
  exact ⟨5,7, by decide⟩

-- If integrated responses agree on each possible start, their differences
-- after any admissible one-step return agree. This proof needs no clock.
theorem reachable {S : Type} (allowed : S → Prop) (next : S → S)
    (closed : ∀ s, allowed s → allowed (next s))
    (E A : S → Int) (k : S → Int)
    (first : ∀ s, E s = A s + k s * E (next s))
    (calibrated : ∀ s, allowed s → E s = 0) :
    ∀ s, allowed s → A s = 0 := by
  intro s hs
  have h := first s
  rw [calibrated s hs, calibrated _ (closed s hs), Int.mul_zero, Int.add_zero] at h
  exact h.symm

#print axioms allStates
#print axioms matrixResidual
#print axioms fourProbes
#print axioms mixedRival
#print axioms reachable
end First
