import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Boost
open Finset Real
-- Use u=t−x and v=t+x. The null shear acts by integer translations.
def V (u v y k : ℤ) := v+4*k*y+4*k^2*u
def Y (u y k : ℤ) := y+2*k*u
theorem form (u v y z k : ℤ) :
    u * V u v y k - Y u y k ^ 2 - z^2 = u*v-y^2-z^2 := by
  unfold V Y
  ring
theorem compose (u v y k l : ℤ) :
    V u (V u v y k) (Y u y k) l = V u v y (k+l) ∧
    Y u (Y u y k) l = Y u y (k+l) := by
  unfold V Y
  constructor <;> ring
theorem parity (u v y k : ℤ) : 2 ∣ V u v y k - v := by
  refine ⟨2*k*y+2*k^2*u, ?_⟩
  unfold V
  ring
theorem collision (u v y k l : ℤ) (ne : k ≠ l)
    (a : Y u y k = Y u y l) (b : V u v y k = V u v y l) : u=0 ∧ y=0 := by
  unfold Y at a
  unfold V at b
  have h : (k-l)*u=0 := by nlinarith
  have hu := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr ne)
  rw [hu] at b
  have h2 : (k-l)*y=0 := by nlinarith
  exact ⟨hu,(mul_eq_zero.mp h2).resolve_left (sub_ne_zero.mpr ne)⟩

theorem finiteOrbit (t x y z : ℤ)
    (finite : ∀ r s : ℤ, (r=t-x ∨ r=t+x) → (s=y ∨ s=z) →
      ∃ k l : ℤ, k≠l ∧ Y r s k = Y r s l ∧ V r (2*t-r) s k = V r (2*t-r) s l) :
    t=0 ∧ x=0 ∧ y=0 ∧ z=0 := by
  obtain ⟨k,l,n,a,b⟩ := finite (t-x) y (.inl rfl) (.inl rfl)
  obtain ⟨p,q,h,c,d⟩ := finite (t+x) z (.inr rfl) (.inr rfl)
  have m := collision _ _ _ _ _ n a b
  have v := collision _ _ _ _ _ h c d
  omega

theorem bessel (c M : ℝ) (h : ∀ n : ℕ, ∑ _i ∈ range n, c^2 ≤ M) : c=0 := by
  by_contra ne
  obtain ⟨n, hn⟩ := exists_nat_gt (M/c^2)
  have q := (div_lt_iff₀ (sq_pos_of_ne_zero ne)).mp hn
  have v := h n
  rw [sum_const,card_range,nsmul_eq_mul] at v
  linarith

#print axioms form
#print axioms compose
#print axioms parity
#print axioms collision
#print axioms finiteOrbit
#print axioms bessel
end Boost
