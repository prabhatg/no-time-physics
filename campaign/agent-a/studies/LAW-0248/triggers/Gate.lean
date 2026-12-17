import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Gate
open Set

-- X = s², Y = χ², c = g². Copositivity for a negative portal.
theorem quartic (X Y a b c : ℝ) (ha : 0 < a) (h : c^2 ≤ a*b) :
    0 ≤ a*X^2+b*Y^2-2*c*X*Y := by
  apply nonneg_of_mul_nonneg_right _ ha
  nlinarith only [sq_nonneg (a*X-c*Y), mul_nonneg (sub_nonneg.mpr h) (sq_nonneg Y)]

-- t is H_initial times proper time. All energies normalized by H_initial².
theorem speed (v s k V E : ℝ)
    (h : v^2/2 + V ≤ E) (lo : E-(k*s)^2/2 ≤ V) :
    v^2 ≤ (k*s)^2 := by linarith

theorem halfDrop (s k V E : ℝ) (h : V ≤ E/2) (lo : E-(k*s)^2/2 ≤ V) :
    E ≤ k^2*s^2 := by nlinarith

theorem envelope (s v : ℝ → ℝ) (T k : ℝ) (ht : 0 ≤ T) (hk : 0 < k)
    (hd : ∀ t ∈ Icc 0 T, HasDerivAt s (v t) t)
    (hb : ∀ t ∈ Icc 0 T, (v t)^2 ≤ (k*s t)^2) :
    (s T)^2 ≤ (s 0)^2 * Real.exp (2*k*T) := by
  let F : ℝ → ℝ := fun t => (s t)^2 * Real.exp (-(2*k*t))
  let D : ℝ → ℝ := fun t => (2*s t*v t-2*k*(s t)^2) * Real.exp (-(2*k*t))
  have diff : ∀ t ∈ Icc 0 T, HasDerivAt F (D t) t := by
    intro t h
    unfold F D
    convert ((hd t h).pow 2).mul (((hasDerivAt_id' t).const_mul (2*k)).neg.exp) using 1
    ring
  have mono : AntitoneOn F (Icc 0 T) := by
    apply antitoneOn_of_hasDerivWithinAt_nonpos (f' := D) (convex_Icc 0 T)
    · exact fun t h => (diff t h).continuousAt.continuousWithinAt
    · exact fun t h => (diff t (interior_subset h)).hasDerivWithinAt
    intro t h
    apply mul_nonpos_of_nonpos_of_nonneg _ (Real.exp_pos _).le
    apply nonpos_of_mul_nonpos_left _ hk
    nlinarith only [hb t (interior_subset h), sq_nonneg (v t-k*s t)]
  have he := mono (left_mem_Icc.mpr ht) (right_mem_Icc.mpr ht) ht
  unfold F at he
  rw [Real.exp_neg, mul_inv_le_iff₀ (Real.exp_pos _)] at he
  simpa using he

theorem curvatureSign (u x ri rf : ℝ) (hu : 0 ≤ u) (hr : 0 ≤ rf)
    (h : rf ≤ ri) (hi : 0 ≤ u+x*ri) : 0 ≤ u+x*rf := by
  rcases le_total x 0 with hx | hx
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg hx (sub_nonneg.mpr h)]
  · exact add_nonneg hu (mul_nonneg hx hr)

#print axioms quartic
#print axioms speed
#print axioms halfDrop
#print axioms envelope
#print axioms curvatureSign

-- D is the absolute tachyonic mass squared. P is bare Planck mass squared.
theorem curvatureGhost (P D w R x : ℝ) (hp : 0 < P) (hd : 0 < D)
    (hR : P*R = D*w) (st : D ≤ x*R) : P-x*w ≤ 0 := by
  apply nonpos_of_mul_nonpos_left _ hd
  nlinarith only [mul_le_mul_of_nonneg_left st hp.le,
    congrArg (fun z : ℝ => x*z) hR]

theorem widthMax (x : ℝ) (h : 0 ≤ x) (k : x ≤ 1) :
    x^2*(1-x)^3 ≤ 108/3125 := by
  have u := sub_nonneg.mpr k
  have hp : 0 ≤ (5*x-2)^2 * (27*(1-x)^3+216*x*(1-x)^2+76*x^2*(1-x)+12*x^3) := by
    positivity
  linarith only [hp]

#print axioms curvatureGhost
#print axioms widthMax

-- f(t) sets a floor on (H_E dt_E / H_i dt_J)^2 at m/H_i = 10.
theorem frameFloor (t : ℝ) :
    0.4975*t < 1/2 + 25*(t-1)^2 := by
  nlinarith only [sq_nonneg (t-1.00995)]

theorem detBound (X Y A B : ℝ) (hb : 0 < B) (hd : 0 < A*B-1) (hy : 0 ≤ Y) :
    -B ≤ (A*B-1)*(-2*X+2*Y+A*X^2+B*Y^2-2*X*Y) := by
  apply le_of_mul_le_mul_left _ hb
  nlinarith only [sq_nonneg ((A*B-1)*X-B), mul_nonneg hd.le (sq_nonneg (B*Y-X)),
    mul_nonneg (mul_nonneg hd.le hb.le) hy]

#print axioms frameFloor
#print axioms detBound
end Gate
