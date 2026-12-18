import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Work
open Finset
variable {ι : Type} [Fintype ι]

-- All final states after a cyclic operation, expressed in the initial
-- energy basis. Ground state proof even for many-body Fock energies.
theorem passive (e p : ι → ℝ) (g : ℝ)
    (lo : ∀ i, g ≤ e i) (pos : ∀ i, 0 ≤ p i) (norm : ∑ i, p i = 1) :
    g ≤ ∑ i, p i * e i := by
  calc
    _ = (∑ i, p i) * g := by rw [norm, one_mul]
    _ = ∑ i, p i * g := Finset.sum_mul _ _ _
    _ ≤ _ := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (lo i) (pos i))

-- Pump probe with equal transition probabilities at the two corners.
theorem boundaryLedger (θ π p : ℝ) :
    p * (2*θ) + p * (2*(π-θ)) = p * (2*π) := by ring

theorem folded (θ π p : ℝ) :
    p * (2*θ) + p * (2*(π-θ)-2*π) = 0 := by ring

theorem rival (d Ω p : ℝ) (hd : 0 < d) (cut : d < Ω) (hp : 0 < p) :
    p*(d-Ω) < 0 ∧ 0 < p*d ∧ p*d < p*(d+Ω) := by
  exact ⟨mul_neg_of_pos_of_neg hp (by linarith), mul_pos hp hd,
    mul_lt_mul_of_pos_left (by linarith) hp⟩

-- A real pulse sequence has equal power on conjugate transitions.
theorem power (x y : ℝ) : x*x+y*y=x*x+(-y)*(-y) := by ring

-- Positive transfer eigenvalues given by the reciprocal roots.
theorem dispersion (B C x : ℝ)
    (r : B*x^2 - (1+B^2+C)*x + B = 0) :
    B * (x-1)^2 = ((B-1)^2+C)*x := by
  linarith

theorem transferSign (B C : ℝ) (b : 1 < B) (c : 0 ≤ C) :
    0 < (B-1)^2 + C := by
  have hr : 0 < (B-1)*(B-1) := mul_pos (by linarith) (by linarith)
  linarith

#print axioms passive
#print axioms boundaryLedger
#print axioms folded
#print axioms rival
#print axioms power
#print axioms dispersion
#print axioms transferSign
end Work
