import Mathlib
namespace L415

theorem tBranch (a b : ℝ) (unitPhase : a^2 + b^2 = 1) (rev : b = -b) :
    b = 0 ∧ (a = 1 ∨ a = -1) := by
  have hb : b = 0 := by linarith
  refine ⟨hb, ?_⟩
  have h : (a-1)*(a+1) = 0 := by nlinarith
  rcases mul_eq_zero.mp h with h | h
  · left; linarith
  · right; linarith

theorem oddMemory (s b c : ℝ) (h : s^2 = 1) :
    (s*b)*(s*c) = b*c := by
  linear_combination b*c*h

theorem realQuartet (a b c d : ℝ) :
    ((a : ℂ) * b * star (c : ℂ) * star (d : ℂ)).im = 0 := by
  simp [Complex.mul_im]

theorem signedPortal (a b c d : ℝ) :
    ((a + b*Complex.I) * (c - d*Complex.I)).im = b*c-a*d := by
  simp [Complex.mul_im, Complex.mul_re]
  <;> ring

theorem lifted (p q : ℝ) : p^2*q^2 = (p*q)^2 := by ring

theorem paired (x a b r s u v : ℝ) (h : r*s = 1) :
    (u-r*x*v)*(1+b*x+a*s*x^2+s*x^3) -
    (v-s*x*u)*(1+a*x+r*b*x^2+r*x^3) =
    (u-v)*(1+x^4) + (u*(b+s)-v*(a+r))*(x+x^3) +
    2*(u*a*s-v*r*b)*x^2 := by
  linear_combination ((b*u-a*v)*x^3+(u-v)*x^4)*h

theorem cubicBreak (c e f : ℝ) (hc : c ≠ 0) (he : 0 ≤ e) (hf : 0 ≤ f) :
    -8*(1+e)*c ≠ 8*(1+f)*c := by
  intro h
  have p := mul_right_cancel₀ hc h
  linarith

theorem noParity (a b c : ℝ) (h : a ≠ 0) (k : b ≠ 0) (eq : c = a*b) :
    c ≠ 0 := by rw [eq]; exact mul_ne_zero h k

#print axioms tBranch
#print axioms oddMemory
#print axioms realQuartet
#print axioms signedPortal
#print axioms lifted
#print axioms paired
#print axioms cubicBreak
#print axioms noParity
end L415
