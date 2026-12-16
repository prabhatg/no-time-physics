import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open scoped RealInnerProductSpace
namespace UV
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- Bounded UV generator with G+G* = B−A, commuting with A+B.
theorem induce (A B G : E →ₗ[ℝ] E) (f : E)
    (ha : ∀ x y, ⟪A x,y⟫=⟪x,A y⟫)
    (hb : ∀ x y, ⟪B x,y⟫=⟪x,B y⟫)
    (g : ∀ x y, ⟪x,G y⟫+⟪G x,y⟫=⟪x,B y - A y⟫)
    (comm : G (A f+B f) = A (G f)+B (G f)) :
    ⟪B f,f⟫ - ⟪A f + B f,G f⟫ =
    ⟪B f,f⟫ + (‖A f‖^2 - ‖B f‖^2)/2 := by
  have h := g (A f+B f) f
  rw [comm, inner_add_left, inner_add_left, ha (G f) f, hb (G f) f] at h
  simp only [inner_add_left, inner_sub_right, real_inner_self_eq_norm_sq] at h
  rw [inner_add_left]
  linarith [real_inner_comm (A f) (B f), real_inner_comm (G f) (A f), real_inner_comm (G f) (B f)]

-- a,b are norm bounds on A and B.
theorem upper (x y f : E) (a b : ℝ)
    (ha : ‖x‖ ≤ a*‖f‖) (hb : ‖y‖ ≤ b*‖f‖) (h : b ≤ 1) :
    ⟪y,f⟫ + (‖x‖^2 - ‖y‖^2)/2 ≤ (b+(a^2-b^2)/2)*‖f‖^2 := by
  have hx := pow_le_pow_left₀ (norm_nonneg _) ha 2
  have hn : 0 ≤ 2*‖f‖-b*‖f‖-‖y‖ := by nlinarith [norm_nonneg f]
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) hn, real_inner_le_norm y f]

-- Split an arbitrary free-energy packet into low and high parts. The signed
-- energy-leg cross term is X, the low attraction Y and the high attraction Z.
theorem lower (l h K c L X Y Z : ℝ)
    (hc : 0 < c) (hn : l^2 ≤ L)
    (cross : X ≤ 2*K*l*h) (low : Y ≤ K*l^2)
    (high : Z ≤ (1-c)*h^2) (hk : 0 ≤ K) :
    -(K+K^2/c)*L ≤ (l^2+h^2)-(X+Y+Z) := by
  have hu : 0 ≤ K+K^2/c := by positivity
  have hsq : 2*K*l*h ≤ c*h^2+K^2/c*l^2 := by
    have aux : (K^2/c)*c = K^2 := div_mul_cancel₀ _ (by positivity)
    apply le_of_mul_le_mul_left _ hc
    nlinarith [sq_nonneg (K*l-c*h),congrArg (fun u : ℝ => u*l^2) aux]
  nlinarith [mul_le_mul_of_nonneg_left hn hu]

#print axioms induce
#print axioms upper
#print axioms lower
end UV
