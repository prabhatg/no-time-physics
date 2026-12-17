import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Budget
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- At a fixed setting, change in chemical potential times C is the charge change.
theorem balance (C : E → E) (a b u : E)
    (sym : ∀ x y, ⟪x,C y⟫ = ⟪y,C x⟫) :
    2 * ⟪u - (1/2:ℝ) • (a+b), C b - C a⟫ =
    (⟪a,C a⟫ - 2 * ⟪u,C a⟫) - (⟪b,C b⟫ - 2 * ⟪u,C b⟫) := by
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, inner_add_left]
  linarith [sym a b]

-- Input to the derivative estimate after Cauchy-Schwarz.
theorem derivative (E2 H W Wp md rate l z : ℝ)
    (hh : 0 ≤ H) (hw : 0 < W) (hrate : 0 ≤ rate)
    (hE : W^2=E2+2*H) (hz : -z ≤ W*l) (hm : -md ≤ 2*rate*E2)
    (hb : 2*W*Wp = -2*z-md) : Wp ≤ rate*W+l := by
  have a := mul_le_mul_of_nonneg_left (show E2 ≤ W^2 by linarith) hrate
  apply le_of_mul_le_mul_left _ hw
  linarith

-- The same comparison at a discrete metric change and recentering.
theorem recenter (E2 F2 H W U r l : ℝ)
    (hh : 0 ≤ H) (hw : 0 ≤ W) (hr : 1 ≤ r) (hl : 0 ≤ l)
    (hE : W^2 = E2+2*H) (hF : U^2 = F2+2*H)
    (h : F2 ≤ r^2*E2 + 2*r*W*l + l^2) : U ≤ r*W+l := by
  have ha := mul_le_mul_of_nonneg_left (show 1 ≤ r^2 by nlinarith) hh
  have hb := congrArg (fun x : ℝ => r^2*x) hE
  dsimp at hb
  have hc : 0 ≤ r*W := mul_nonneg (by linarith) hw
  have hd : U^2 ≤ (r*W+l)^2 := by linarith
  nlinarith [show 0 ≤ r*W+l by linarith]

theorem chain (W B r l : ℕ → ℝ) (n : ℕ)
    (h0 : W 0 ≤ B 0) (hr : ∀ i, 1 ≤ r i)
    (ha : ∀ i, W (i+1) ≤ r i * W i + l i)
    (hb : ∀ i, B (i+1) = r i * B i + l i) : W n ≤ B n := by
  induction n with
  | zero => exact h0
  | succ n ih =>
    rw [hb]
    exact (ha n).trans (add_le_add (mul_le_mul_of_nonneg_left ih (show 0 ≤ r n by linarith [hr n])) (le_refl (l n)))

theorem projection (x u : E) (h : ⟪u,u⟫ = 1) :
    ⟪x-⟪x,u⟫ • u,x-⟪x,u⟫ • u⟫ + ⟪x,u⟫^2 = ⟪x,x⟫ := by
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
             h, real_inner_comm x u]
  ring

theorem pulse (x a : ℝ) (hx : -a ≤ x) (hy : x ≤ a) :
    (a-x)^2 ≤ 4*a^2 := by nlinarith

theorem rotation (x t s a : ℝ) (h : t^2+s^2=1) :
    (x*t)^2+(x*s)^2=x^2 ∧ (x*t+2*a)^2-(x*t)^2=4*a*(x*t+a) := by
  constructor
  · rw [mul_pow,mul_pow,←mul_add,h,mul_one]
  · ring

theorem pump (a b d : ℝ) : (b-a)^2*d^2*a+(a-b)^2*d^2*b=(b-a)^2*(a+b)*d^2 := by ring
#print axioms balance
#print axioms derivative
#print axioms recenter
#print axioms chain
#print axioms projection
#print axioms pulse
#print axioms rotation
#print axioms pump
end Budget
