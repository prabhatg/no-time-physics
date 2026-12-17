import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Sextic

-- J= r²/(6Φ), J' = -l J, K=l²/4 + J w². Substitution in the coupled Einstein equations.
theorem conservation (l w h J up ux acc : ℝ) (hw : 2*J*acc = 2*J*(l-3*h)*w-ux) :
    l*(-3*h*l-2*J*w^2-2*up)/2 -l*J*w^2+2*J*w*acc+up*l+ux*w =
    -6*h*(l^2/4+J*w^2) := by
  nlinarith only [congrArg (fun z : ℝ => w*z) hw]

theorem saddle (z : ℝ) :
    (z-1)*(1+3*z)*(1-3*z/4)+3*(1-z)^2*(1+z)/2 =
      (1-z)*(2-9*z+3*z^2)/4 := by ring

theorem square (a B W k : ℝ) :
    (W+k*(a-B)^2)*(W+k*B^2)-k*W*a^2 = (W-k*B*(a-B))^2 := by ring

theorem wall (a B W k E : ℝ) (hw : 0 < W) (hk : 0 < k)
    (he : W+k*(a-B)^2 ≤ E*a^2) :
    k*W*a^2 ≤ E*a^2*(W+k*B^2) := by
  have h := mul_le_mul_of_nonneg_right he (show 0 ≤ W+k*B^2 by positivity)
  nlinarith only [h,square a B W k,sq_nonneg (W-k*B*(a-B))]

theorem healthy (a B : ℝ) (ha : 0 < a) (he : 25*(a-B)^2 ≤ 17*a^2) :
    0 < B ∧ a < 6*B := by
  by_contra! h
  have hb : B ≤ a/6 := by
    rcases le_or_gt B 0 with h1|h1
    · linarith
    · linarith [h h1]
  nlinarith [mul_nonneg (show 0 ≤ a-6*B by linarith) (show 0 ≤ 11*a-6*B by linarith)]

theorem lowerPhi (a z : ℝ) (ha : 0 < a)
    (hk : 25*(a-(1-3*z/4))^2 ≤ 17*a^2) (hw : (1-z)^2*(1+z) ≤ 17*a^2) :
    1/20 < a := by
  by_contra! h
  rcases le_or_gt z (6/5) with h1|h1
  · nlinarith [mul_nonneg (show 0 ≤ (1-3*z/4)-2*a by linarith)
      (show 0 ≤ (1-3*z/4) by linarith)]
  · have hs : 1/25 ≤ (1-z)^2 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left h1.le (sq_nonneg (1-z))]

-- P(X) = det(H-X I) r²
theorem characteristic (k t x : ℝ) :
    (4*k-x)*(192+54*k-t*x)-216*k^2 =
    768*k-(192+54*k+4*k*t)*x + t*x^2 := by ring

theorem poleLow (k t x : ℝ) (hk : 25 ≤ k) (ht : t ≤ 1) (hp : 0 ≤ t)
    (hx : 0 ≤ x) (h : 768*k-(192+54*k+4*k*t)*x + t*x^2 = 0) :
    1169/100 < x := by
  by_contra! hh
  have h1 : 192+54*k+4*k*t ≤ 192+58*k := by nlinarith
  nlinarith only [hk,h,mul_nonneg hp (sq_nonneg x),mul_le_mul_of_nonneg_right h1 hx,
    mul_le_mul_of_nonneg_left hh (show 0 ≤ 192+58*k by linarith)]

theorem poleHigh (k t x : ℝ) (hk : 25 ≤ k) (ht : 0 ≤ t) (hx : x ≤ 4*k)
    (h : 768*k-(192+54*k+4*k*t)*x + t*x^2 = 0) :
    x < 128/9 := by
  by_contra! hh
  nlinarith only [h,hh,mul_nonneg (mul_nonneg ht (show 0 ≤ x by linarith))
    (sub_nonneg.mpr hx),mul_le_mul_of_nonneg_left hh (show 0 ≤ k by linarith)]

#print axioms conservation
#print axioms saddle
#print axioms square
#print axioms wall
#print axioms healthy
#print axioms lowerPhi
#print axioms characteristic
#print axioms poleLow
#print axioms poleHigh
end Sextic
