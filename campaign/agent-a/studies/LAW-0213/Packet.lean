import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
open scoped RealInnerProductSpace
namespace Packet
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- x=A f, y=B f, z=G f for a normalized real packet f.
theorem finite (f x y z : E) (a b : ℝ)
    (generator : 2 * ⟪f,z⟫ = b-a) :
    |(b-⟪x+y,z⟫) - (b+(a^2-b^2)/2)| ≤
      (‖x-a • f‖ + ‖y-b • f‖) * ‖z‖ := by
  have e : (b-⟪x+y,z⟫) - (b+(a^2-b^2)/2) =
      -⟪(x-a • f)+(y-b • f),z⟫ := by
    simp only [inner_add_left, inner_sub_left, real_inner_smul_left]
    nlinarith [congrArg (fun t => (a+b)*t) generator]
  rw [e, abs_neg]
  exact le_trans (abs_real_inner_le_norm _ _) (mul_le_mul_of_nonneg_right
    (norm_add_le _ _) (norm_nonneg _))

theorem obstruction (f x y z : E) (a b d : ℝ)
    (generator : 2 * ⟪f,z⟫ = b-a)
    (lo : 0 ≤ b) (hi : b ≤ 2)
    (small : 1 + d + (‖x-a • f‖ + ‖y-b • f‖) * ‖z‖ < a^2/2) :
    1 < b-⟪x+y,z⟫-d := by
  have h := (abs_le.mp (finite f x y z a b generator)).1
  nlinarith [mul_nonneg lo (sub_nonneg.mpr hi)]

theorem cap (r h w : ℝ) (hr : 0 ≤ r) (hh : 0 ≤ h) (hw : h ≤ w) :
    (2-r)*h ≤ 2*w := by nlinarith [mul_nonneg hr hh]
#print axioms finite
#print axioms obstruction
#print axioms cap
end Packet
namespace Packet
-- z = sqrt(vp vq), u = weighted angular mean of A0 delta.
theorem angular (z u : ℝ) (hz : 0 ≤ z) (hz' : z ≤ 1) (hu : u ≤ 1/2) :
    2*z - (z^3+z^5)/2*u ≤ 2-u := by
  have h : 0 ≤ 1 - (z^3+z^5)/2 := by
    have t : z^3 ≤ 1 := pow_le_one₀ hz hz'
    have w : z^5 ≤ 1 := pow_le_one₀ hz hz'
    linarith
  have p : 0 ≤ (1-z)^2*(z^3+2*z^2+4*z+6) := by positivity
  nlinarith [mul_le_mul_of_nonneg_right hu h]
theorem density (x r c : ℝ) (hx : x ≤ 1) (hr : 0 ≤ r) (hc : c ≤ 1) :
    (1+x)/2 * ((1+c)/2) ≤ (1+r+x*c)/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hc)]
theorem speed (p q u v z : ℝ) (hp : 0 < p) (hq : 0 < q)
    (ord : 0 ≤ (p-q)*(u-v)) (mean : 2*z ≤ u+v) :
    z*(p+q) ≤ p*u+q*v := by
  nlinarith [mul_le_mul_of_nonneg_right mean (show 0 ≤ p+q by linarith)]
#print axioms angular
#print axioms density
#print axioms speed
end Packet
