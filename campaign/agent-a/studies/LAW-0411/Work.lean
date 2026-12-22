import Mathlib

namespace L411

-- Courant-Fischer witness formulation. f cuts out the retained hyperplane.
theorem retained {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (D P : E →ₗ[ℂ] E) (f : E →ₗ[ℂ] ℂ) (u v : E) (s : ℝ)
    (free : ∀ a b : ℂ, a • u + b • v = 0 → a = 0 ∧ b = 0)
    (lower : ∀ a b : ℂ, s * ‖a • u + b • v‖ ≤ ‖D (a • u + b • v)‖)
    (fix : ∀ w, f w = 0 → P w = w) :
    ∃ w, w ≠ 0 ∧ f w = 0 ∧ P w = w ∧ s * ‖w‖ ≤ ‖D w‖ := by
  by_cases h : f u = 0
  · refine ⟨(1 : ℂ) • u + (0 : ℂ) • v, ?_, ?_, ?_, lower 1 0⟩
    · exact fun e => one_ne_zero (free 1 0 e).1
    · simp [h]
    · apply fix
      simp [h]
  · have hz : f (f v • u + (-f u) • v) = 0 := by
      simp only [map_add, map_smul, smul_eq_mul]
      ring
    refine ⟨_, ?_, hz, fix _ hz, lower (f v) (-f u)⟩
    intro e
    exact h (neg_eq_zero.mp (free _ _ e).2)

theorem interlace {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (D P : E →ₗ[ℂ] E) (f : E →ₗ[ℂ] ℂ) (u v : E) (s t : ℝ)
    (free : ∀ a b : ℂ, a • u + b • v = 0 → a = 0 ∧ b = 0)
    (lower : ∀ a b : ℂ, s * ‖a • u + b • v‖ ≤ ‖D (a • u + b • v)‖)
    (fix : ∀ w, f w = 0 → P w = w)
    (upper : ∀ w, ‖D (P w)‖ ≤ t * ‖w‖) : s ≤ t := by
  obtain ⟨w, hw, _, hp, hs⟩ := retained D P f u v s free lower fix
  have hu := upper w
  rw [hp] at hu
  exact le_of_mul_le_mul_right (hs.trans hu) (norm_pos_iff.mpr hw)

-- A sterile vector in the kernel tests the active weight through the
-- Takagi relation. No assertion of a repeated Takagi value.
theorem weak {E : Type*} [NormedAddCommGroup E] [NormedSpace ℂ E]
    (V M C : E →ₗ[ℂ] E) (u a : E) (d e : ℝ) (hd : 0 < d)
    (block : M u = (d : ℂ) • a) (rel : V (M u) = C u)
    (bound : ‖C u‖ ≤ e) : ‖V a‖ ≤ e / d := by
  rw [block, map_smul] at rel
  rw [le_div_iff₀ hd, mul_comm]
  rw [← rel, norm_smul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hd] at bound
  exact bound

theorem singularKernel {E : Type*} [AddCommGroup E] [Module ℂ E]
    (D F R Y : E →ₗ[ℂ] E) (l s : E) (h : D l + F s = 0) (k : Y s = 0) :
    (0 : E) = 0 ∧ D l + R 0 + F s = 0 ∧ Y s = 0 := by
  simp [h,k]
-- General multiplicative lift (instantiate with each exterior power in
-- the operator norm). No diagonality, commutativity or normality assumed.
theorem exteriorBound {R S : Type*} [Monoid R] [NormedRing S]
    (W : R →* S) (D B T : R) (ht : ‖W T‖ = ‖W D‖) :
    ‖W (D * B * T)‖ ≤ ‖W D‖^2 * ‖W B‖ := by
  rw [map_mul, map_mul]
  calc
    _ ≤ ‖W D * W B‖ * ‖W T‖ := norm_mul_le _ _
    _ ≤ ‖W D‖ * ‖W B‖ * ‖W T‖ :=
      mul_le_mul_of_nonneg_right (norm_mul_le _ _) (norm_nonneg _)
    _ = _ := by rw [ht]; ring

theorem spectralProduct (l m d e M N : ℝ) (hM : 0 < M) (hN : 0 < N)
    (h : l*m ≤ (d*e)^2*(1/(M*N))) :
    l*m*M*N ≤ (d*e)^2 := by
  rw [mul_assoc (l*m) M N]
  apply (le_div_iff₀ (mul_pos hM hN)).mp
  simpa only [← mul_div_assoc, mul_one] using h

#print axioms retained
#print axioms interlace
#print axioms weak
#print axioms singularKernel
#print axioms exteriorBound
#print axioms spectralProduct
end L411
