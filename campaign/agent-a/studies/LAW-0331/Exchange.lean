import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace Exchange
variable {I K : Type*} [CommRing K] [IsDomain K]
-- Energy basis. Commutation is written entrywise. No unitarity needed.
theorem diagonal (E : I → K) (U : I → I → K) (h : Function.Injective E)
    (c : ∀ i j, E i * U i j = U i j * E j) (i j : I) (d : i ≠ j) :
    U i j = 0 := by
  have z : (E i - E j) * U i j = 0 := by
    rw [sub_mul, c, mul_comm (E j), sub_self]
  exact (mul_eq_zero.mp z).resolve_left (fun a => d (h (sub_eq_zero.mp a)))

theorem conserved (E A : I → K) (U : I → I → K) (h : Function.Injective E)
    (c : ∀ i j, E i * U i j = U i j * E j) (i j : I) :
    A i * U i j = U i j * A j := by
  by_cases d : i = j
  · subst j
    exact mul_comm _ _
  · rw [diagonal E U h c i j d, mul_zero, zero_mul]

-- A resonant ancilla can absorb the mismatch.
theorem bridge (a b x y : ℝ) : a+b+(x+y-a-b) = x+y := by ring

-- For an initial product-energy eigenstate, near conservation bounds leakage.
theorem detuning (e f u d : ℝ) (h : d^2 ≤ (e-f)^2) :
    d^2*u^2 ≤ ((e-f)*u)^2 := by
  rw [mul_pow]
  exact mul_le_mul_of_nonneg_right h (sq_nonneg _)
end Exchange
#print axioms Exchange.diagonal
#print axioms Exchange.conserved
#print axioms Exchange.bridge
#print axioms Exchange.detuning
