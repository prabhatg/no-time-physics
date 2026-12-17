import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Anomaly
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- e^(i w t), drive amplitude one, state X+iY. M is the symmetrized relaxation.
theorem quadrature (M : E → E) (c X Y : E) (w : ℝ) (hw : 0 < w)
    (hs : ∀ a b, ⟪M a, b⟫ = ⟪a, M b⟫)
    (hr : M (c-X) = (-w) • Y) (hi : M Y = (-w) • X) :
    ⟪X,X⟫ + ⟪Y,Y⟫ = ⟪c,X⟫ := by
  have h := hs (c-X) Y
  rw [hr, hi, real_inner_smul_left, real_inner_smul_right, inner_sub_left] at h
  apply mul_left_cancel₀ hw.ne'
  linarith

theorem half (c X Y : E) (h : ⟪X,X⟫ + ⟪Y,Y⟫ = ⟪c,X⟫) :
    -⟪c,Y⟫ ≤ ⟪c,c⟫/2 := by
  have a := real_inner_self_nonneg (x := X+X-c)
  have b := real_inner_self_nonneg (x := Y+Y+c)
  simp only [inner_sub_left,inner_sub_right,inner_add_left,inner_add_right] at a b
  linarith [real_inner_comm X c, real_inner_comm Y c]

theorem bound (M : E → E) (c X Y : E) (w : ℝ) (hw : 0 < w)
    (hs : ∀ a b, ⟪M a, b⟫ = ⟪a, M b⟫)
    (hr : M (c-X) = (-w) • Y) (hi : M Y = (-w) • X) :
    ⟪c,M (c-X)⟫ ≤ w*⟪c,c⟫/2 := by
  have hh := mul_le_mul_of_nonneg_left (half c X Y (quadrature M c X Y w hw hs hr hi)) hw.le
  rw [hr, real_inner_smul_right]
  linarith

theorem optimum (x : ℝ) :
    (20/33)*x^2 + (4/11)*x*(1/3-x) + (21/22)*(1/3-x)^2 =
    4/79 + (79*x-17)^2/5214 := by ring

theorem energy (v u r d : ℝ) :
    v*r*(v-u) = u*(r*(v-u)-d*u)+r*(v-u)^2+d*u^2 := by ring

theorem noise (g d w : ℝ) :
    d^2+w^2+g*d = d*(g+d)+w^2 := by ring

#print axioms quadrature
#print axioms half
#print axioms bound
#print axioms optimum
#print axioms energy
#print axioms noise
end Anomaly
