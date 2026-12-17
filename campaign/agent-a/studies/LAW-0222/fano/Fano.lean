import Mathlib.Analysis.SpecialFunctions.Integrals
open Real
namespace Fano

/-- Signed angular reduction leaves two equal copies of this complex triangle. -/
theorem triangle (s : ℂ) (hs : 1 < s.re) :
    (∫ u : ℝ in (0:ℝ)..1, ∫ v : ℝ in (0:ℝ)..u, ((u-v:ℝ):ℂ)^(s+1)) =
    1/((s+2)*(s+3)) := by
  have h1 : -1 < (s+1).re := by simp; linarith
  have h2 : -1 < (s+1+1).re := by simp; linarith
  have n2 : s+1+1 ≠ 0 := by
    intro h
    have := congrArg Complex.re h
    simp at this
    linarith
  have n3 : s+1+1+1 ≠ 0 := by
    intro h
    have := congrArg Complex.re h
    simp at this
    linarith
  have aux (u : ℝ) : (∫ v : ℝ in (0:ℝ)..u, ((u-v:ℝ):ℂ)^(s+1)) =
      (u:ℂ)^(s+1+1)/(s+1+1) := by
    rw [intervalIntegral.integral_comp_sub_left (fun x : ℝ => (x:ℂ)^(s+1)) u,
        sub_self, sub_zero, integral_cpow (Or.inl h1), Complex.ofReal_zero,
        Complex.zero_cpow n2, sub_zero]
  simp_rw [aux]
  rw [intervalIntegral.integral_div, integral_cpow (Or.inl h2), Complex.ofReal_zero,
    Complex.zero_cpow n3, Complex.ofReal_one, Complex.one_cpow, sub_zero,
    div_div]
  ring

theorem mellin (s : ℂ) (hs : 1 < s.re) :
    (π:ℂ)^2/(8*s)*2*
    (∫ u : ℝ in (0:ℝ)..1, ∫ v : ℝ in (0:ℝ)..u, ((u-v:ℝ):ℂ)^(s+1))^2 =
    (π:ℂ)^2/(4*s*(s+2)^2*(s+3)^2) := by
  rw [triangle s hs]
  simp only [div_eq_mul_inv, mul_inv_rev, mul_pow, inv_pow]
  ring

theorem cancel (G Z J W : ℝ) (g : G ≠ 0) (z : Z ≠ 0) :
    3/(2*π*G)*(π^2/6)/Z * W^2 * J + (-π/(8*G*Z)) * W^2 * (2*J) = 0 := by
  have hp := Real.pi_pos.ne'
  field_simp
  ring

theorem dlp (x c : ℝ) (hc : c^2 = 1) :
    0 ≤ 3+4*c*x+(2*x^2-1) := by
  have eq : 3+4*c*x+(2*x^2-1) = 2*(1+c*x)^2 := by
    rw [add_sq, mul_pow, hc]
    ring
  rw [eq]
  positivity

/-- Algebraic form of the exact squared modulus after functional equations. -/
theorem modulus (t p c : ℝ) (hp : 0 < p) :
    p^4/(16*(1+t^2)^3*(4+t^2)^2) *
      ((1+t^2)*(t*c)^2/(4*p^4)) =
    (t*c/(8*(1+t^2)*(4+t^2)))^2 := by
  field_simp
  ring

/-- Any partial integration of the dominating tail. -/
theorem tail (Y R : ℝ) (hy : 0 < Y) (hr : Y ≤ R) (n : ℕ) :
    (∫ t : ℝ in Y..R, t ^ ((-2:ℝ)-n)) ≤ Y ^ ((-1:ℝ)-n)/(1+n) := by
  have h : (0:ℝ) ∉ Set.uIcc Y R := by
    rw [Set.uIcc_of_le hr]
    exact fun hz => (not_le_of_gt hy) hz.1
  rw [integral_rpow (Or.inr ⟨by linarith [(Nat.cast_nonneg (α := ℝ) n)],h⟩),
      show (-2:ℝ)-n+1 = -1-n by ring, show (-1:ℝ)-n = -(1+n) by ring,
      div_neg, ←neg_div, neg_sub]
  exact div_le_div_of_nonneg_right (sub_le_self _ (Real.rpow_nonneg (hy.le.trans hr) _)) (by positivity)

#print axioms triangle
#print axioms mellin
#print axioms cancel
#print axioms dlp
#print axioms modulus
#print axioms tail
end Fano
