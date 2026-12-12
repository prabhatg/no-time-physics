import Lean
namespace Law0077

theorem square_nonnegative (x : Int) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Int.mul_nonneg hx hx
  · have h : x ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos h h

-- In a spectral basis, the 2x2 principal minor of either sign
-- of a semidefinite line with one zero diagonal is nonnegative.
-- r and i are denominator-cleared components of the off-diagonal.
theorem zero_corner (a r i : Int) (minor : r*r+i*i ≤ a*0) :
    r = 0 ∧ i = 0 := by
  have hr : 0 ≤ r*r := square_nonnegative r
  have hi : 0 ≤ i*i := square_nonnegative i
  simp only [Int.mul_zero] at minor
  have er : r*r = 0 := by omega
  have ei : i*i = 0 := by omega
  exact ⟨(Int.mul_eq_zero.mp er).elim id id, (Int.mul_eq_zero.mp ei).elim id id⟩

-- Conditional spectral obstruction over any scalar type with a
-- definite squared magnitude and an antisymmetric order on magnitudes.
-- A line restricted to its own eigenvector and one from another phase
-- has a zero second diagonal. Its signed PSD minor forces |iA_ij/2|² ≤ 0.
theorem spectral_commutation {α β : Type} [LE β]
    (zero : α) (z : β) (mul : α → α → α)
    (comm : ∀ a b, mul a b = mul b a) (rz : ∀ a, mul a zero = zero)
    (weight : α → β) (pos : ∀ a, z ≤ weight a)
    (definite : ∀ a, weight a = z → a = zero)
    (anti : ∀ x y : β, x ≤ y → y ≤ x → x = y)
    {n : Nat} (s : Fin n → α) (a : Fin n → Fin n → α)
    (minor : ∀ i j, s i ≠ s j → weight (a i j) ≤ z) :
    ∀ i j, mul (s i) (a i j) = mul (a i j) (s j) := by
  intro i j
  by_cases h : s i = s j
  · rw [h, comm]
  · have hz := definite _ (anti _ _ (minor i j h) (pos _))
    rw [hz, comm zero, rz, rz]

-- Gauss flux equals minus the polarization change on the matter star.
theorem continuity (e p j : Int) (de : e = -j) (dp : p = j) :
    e+p=0 := by omega

-- The vertex divergence of any oriented plaquette update cancels.
theorem boundary_squared (a b c d : Int) :
    (a-b)+(b-c)+(c-d)+(d-a)=0 := by omega

theorem local_balance (dj de dp ej pj : Int) (hj : dj=ej-pj)
    (he : de= -ej) (hp : dp=pj) : dj+de+dp=0 := by omega

-- A nonzero modular image cannot come from a zero integer numerator.
theorem residue_certificate (num modulus : Int) (h : num % modulus ≠ 0) :
    num ≠ 0 := by
  intro h0
  subst num
  simp at h
end Law0077

namespace Law0077
-- Factorization of dynamics through the measured map.  The hypotheses
-- state linearity on differences, F/2 commuting with S, and R L = id.
theorem autonomous {V : Type} [Sub V] (S F L R : V → V)
    (lin : ∀ x y, S (x-y) = S x - S y)
    (skew : ∀ x, S (F x) = F (S x)) (inv : ∀ x, R (L x) = x)
    (z w : V) :
    L (S z - F (S w)) = L (S (R (L (z-F w)))) := by
  rw [inv, lin, skew]

theorem hidden_pair {V : Type} [Sub V] (S F L R : V → V)
    (lin : ∀ x y, S (x-y) = S x - S y)
    (skew : ∀ x, S (F x) = F (S x)) (inv : ∀ x, R (L x) = x)
    (z w u v : V) (same : L (z-F w) = L (u-F v)) :
    L (S z - F (S w)) = L (S u - F (S v)) := by
  rw [autonomous S F L R lin skew inv z w, autonomous S F L R lin skew inv u v, same]

theorem measured_energy {V E : Type} (S L R : V → V) (energy : V → E)
    (inv : ∀ x, R (L x) = x) (orth : ∀ x, energy (S x) = energy x)
    (u : V) : energy (R (L (S (R u)))) = energy (R u) := by
  rw [inv, orth]
end Law0077
