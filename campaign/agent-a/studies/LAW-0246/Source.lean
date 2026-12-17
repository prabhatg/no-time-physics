import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Source
-- p=P/T^4, f=Theta/T^4. Derivatives in log T.
theorem clock (p f fp D : ℝ)
    (h : D*(12*p+3*f)=12*p+7*f+fp) :
    (4*(3*p+f)-f)*D=4*(3*p+f)+3*f+fp := by linarith

-- Match densities, not temperatures. u and w below are both trace fractions.
theorem matched (D u w A B r : ℝ) (hw : w < 4) :
    let d := D*(4-u)/(4-w)
    let q := (w-u)/(4-w)
    d*A - D*A = q*(D*A) ∧
    d*(B+w*r)-D*(B+u*r)=q*(D*B+4*r*D) := by
  dsimp
  have h : 4-w ≠ 0 := by linarith
  constructor <;> field_simp <;> ring

theorem forcing (w u e : ℝ) (h : |w-u| ≤ e*u) (b : (1+e)*u<4) :
    |(w-u)/(4-w)| ≤ e*u/(4-(1+e)*u) := by
  have c : w ≤ (1+e)*u := by linarith [le_abs_self (w-u)]
  have d : 0<4-w := by linarith
  rw [abs_div,abs_of_pos d]
  exact div_le_div₀ (by linarith [abs_nonneg (w-u)]) h (by linarith) (by linarith)

-- Symmetric part of the normalized (Y,2(h-sqrt r)) Jacobian.
theorem rayleigh (a b x y L : ℝ) (hl : 0≤L) (hc : a^2+b^2≤L^2) :
    (3-a)*x^2+2*b*x*y+(3+a)*y^2 ≤ (3+L)*(x^2+y^2) := by
  have h : (a*(y^2-x^2)+b*(2*x*y))^2 ≤ (L*(x^2+y^2))^2 := by
    nlinarith only [sq_nonneg (b*(y^2-x^2)-a*(2*x*y)),
      mul_le_mul_of_nonneg_right hc (sq_nonneg (x^2+y^2))]
  have bound : a*(y^2-x^2)+b*(2*x*y) ≤ L*(x^2+y^2) := by
    nlinarith [mul_nonneg hl (add_nonneg (sq_nonneg x) (sq_nonneg y))]
  linarith

theorem covariance (a b c : ℝ) (hc : -1 ≤ c) (hc' : c ≤ 1) :
    (|a| - |b|)^2 ≤ a^2+2*c*a*b+b^2 ∧ a^2+2*c*a*b+b^2 ≤ (|a| + |b|)^2 := by
  have h : |c*a*b| ≤ |a| * |b| := by
    rw [abs_mul,abs_mul]
    have hc2 : |c| ≤ 1 := abs_le.mpr ⟨hc,hc'⟩
    have ha : |c| * |a| ≤ |a| := by simpa using mul_le_mul_of_nonneg_right hc2 (abs_nonneg a)
    exact mul_le_mul_of_nonneg_right ha (abs_nonneg b)
  obtain ⟨l,r⟩ := abs_le.mp h
  constructor <;> nlinarith [l,r, sq_abs a, sq_abs b]

#print axioms clock
#print axioms matched
#print axioms forcing
#print axioms rayleigh
#print axioms covariance
end Source
