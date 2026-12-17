import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
namespace Periodic

-- In char 2 a primitive odd root of order > 3 is safe on the axis.
theorem axis {F : Type} [Field F] (z w : F) (h2 : (2:F)=0)
    (inv : z*w=1) (h₁ : z≠1) (h₃ : z^3≠1) : z+w≠0 ∧ z+w≠1 := by
  constructor
  · intro h
    have t : (z-1)^2=0 := by
      linear_combination z*h - inv - z*h2
    exact h₁ (sub_eq_zero.mp (sq_eq_zero_iff.mp t))
  · intro h
    apply h₃
    linear_combination (z+1)*z*h - (z+1)*inv - h2

-- Scalar-shifted nilpotent cannot support another scalar eigenvalue.
theorem noResonance {F V : Type} [Field F] [AddCommGroup V] [Module F V]
    (A : V →ₗ[F] V) (s t : F) (v : V)
    (hs : s=0 ∨ s=1) (ht : t≠0 ∧ t≠1)
    (nil : A (A (A (A v)))=0) (eig : A v=(t-s) • v) : v=0 := by
  have a : t-s≠0 := sub_ne_zero.mpr (by rcases hs with rfl|rfl; exact ht.1; exact ht.2)
  simpa [eig, map_smul, smul_eq_zero, a] using nil

theorem positive (k w u v l : ℝ)
    (cap : k^2 * (1-u) ≤ w^2)
    (outside : k^2 * v ≤ 4*w^2)
    (mass : l ≥ u-v) (ratio : 5*w^2 < k^2) : 0 < l := by
  have : 0 < k^2*(u-v) := by nlinarith
  exact lt_of_lt_of_le (pos_of_mul_pos_right this (sq_nonneg k)) mass

theorem leakage (c d w e k : ℝ) (hc : c ≠ 0)
    (he : e≠k) (rel : (e-k)*c=w*d) : d ≠ 0 := by
  intro h
  exact (mul_ne_zero (sub_ne_zero.mpr he) hc) (by simpa [h] using rel)

theorem exceptions (n : ℕ) (h : 5 ≤ n) : 6*n+19 < n^3 := by
  nlinarith [Nat.mul_le_mul_right n h, Nat.mul_le_mul_right (n*n) h]

#print axioms axis
#print axioms noResonance
#print axioms positive
#print axioms leakage
#print axioms exceptions
end Periodic
