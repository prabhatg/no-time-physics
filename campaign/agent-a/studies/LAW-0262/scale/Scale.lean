import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Scale

-- All masses and the two orientations are positive at the vacuum.
theorem aligned (s F A : ℝ) (hs : 0<s) (hF : 0<F) (hA : 0<A)
    (h : (A*s)^2 = F^2) : A*s = F := by
  nlinarith [sq_nonneg (A*s-F), mul_pos hA hs, mul_pos (mul_pos hA hs) hF]

-- Hessian components for positive normal stiffness K and stabilizer U.
def radial (K U a b : ℝ) := K*a^2+U*b^2
def mix (K U a b : ℝ) := K*a+U*b

theorem hessian (K U a b x y : ℝ) :
    radial K U a b*x^2 - 2*mix K U a b*x*y+(K+U)*y^2 =
    K*(y-a*x)^2+U*(y-b*x)^2 := by
  unfold radial mix
  ring

theorem tangent (K U a b : ℝ) :
    radial K U a b - 2*mix K U a b*a + (K+U)*a^2 = U*(a-b)^2 := by
  unfold radial mix
  ring

theorem determinant (K U a b : ℝ) :
    radial K U a b*(K+U)-(mix K U a b)^2=K*U*(a-b)^2 := by
  unfold radial mix
  ring

theorem variationalCap (K U a b L : ℝ)
    (h : ∀ x y : ℝ, L*(x^2+y^2) ≤ K*(y-a*x)^2+U*(y-b*x)^2) :
    L*(1+a^2) ≤ U*(a-b)^2 := by
  simpa using h 1 a

theorem lowerByTrace (l h tr det : ℝ) (p : l+h=tr) (q : l*h=det) :
    det ≤ tr*l := by
  rw [← p, ← q]
  nlinarith [sq_nonneg l]

theorem capViaEigenvalues (K U a b l h : ℝ) (hk : 0 < K) (hu : 0 ≤ U)
    (p : K ≤ h) (q : l*h=K*U*(a-b)^2) :
    l ≤ U*(a-b)^2 := by
  have hp : 0 < h := lt_of_lt_of_le hk p
  by_contra! r0
  have bad := mul_lt_mul_of_pos_right r0 hp
  have r := mul_le_mul_of_nonneg_right p (show 0 ≤ U*(a-b)^2 by positivity)
  linarith

theorem heavyAtLeast (K U a b l h : ℝ) (hs : l ≤ h)
    (p : l+h=radial K U a b+(K+U)) (q : l*h=K*U*(a-b)^2) :
    K+U ≤ h := by
  by_contra! r
  have pos := mul_pos (sub_pos.mpr (lt_of_le_of_lt hs r)) (sub_pos.mpr r)
  have id : (K+U-l)*(K+U-h) = -(mix K U a b)^2 := by
    linear_combination -(K+U)*p + q - determinant K U a b
  rw [id] at pos
  nlinarith [sq_nonneg (mix K U a b)]

theorem lightDirection (K U a b z l : ℝ)
    (e : (K+U-l)*z=mix K U a b) :
    (K+U-l)*(z-a)=a*l-U*(a-b) := by
  unfold mix at e
  linear_combination e

theorem pinned (K U a b r : ℝ)
    (e : (K+U)*r=mix K U a b) :
    (K+U)*(radial K U a b - mix K U a b*r) = K*U*(a-b)^2 := by
  linear_combination determinant K U a b - mix K U a b*e

theorem origin (g U S : ℝ) :
    g^2 * ((0:ℝ)^2 - 0)^2 + U/2 * (0-S)^2 = U*S^2/2 := by ring

theorem stationary (F M P d L : ℝ) (e : F^2=M*P)
    (v : 2*F^2*L=M*P*(1+d*L)) (p : 0 < M*P) :
    (2-d)*L=1 := by
  rw [e] at v
  apply (mul_left_cancel₀ p.ne')
  linear_combination v

theorem sexticSlope (M P x : ℝ) :
    M^2*(-P^2*x)+x^5=x*(x^2-M*P)*(x^2+M*P) := by ring

theorem sexticMass (M P F : ℝ) (h : F^2=M*P) :
    -M^2*P^2+5*F^4=4*M^2*P^2 := by
  linear_combination 5*(F^2+M*P)*h

theorem fluxEnergy (h c t : ℝ) : h*(h-c*t) - (h^2/2 - h*c*t) = h^2/2 := by ring

theorem sharedNull (a b : ℝ) :
    a^2*b + a*b*(-a) = 0 ∧ a*b*b+b^2*(-a)=0 := by constructor <;> ring

theorem gramArea (a b c d : ℝ) :
    (a^2+c^2)*(b^2+d^2)-(a*b+c*d)^2=(a*d-b*c)^2 := by ring

theorem paired (x y t : ℝ) :
    (x+y-t)^2/2+(-x+y+t)^2/2=(x-t)^2+y^2 := by ring

theorem flatRelax (a b x y : ℝ) (q : b*y = -a*x) : (a*x+b*y)^2 = 0 := by rw [q];ring

-- Squared eigenvalues l ≤ h. A is the full radial curvature, a the radial
-- slope of the common channel and b its angular slope.
theorem partialCap (a b A l h : ℝ) (rad : A ≤ h) (pos : 0 ≤ l)
    (det : l*h = b^2*(A-a^2)) : A*l ≤ b^2*(A-a^2) := by
  rw [← det, mul_comm l]
  exact mul_le_mul_of_nonneg_right rad pos

theorem selector (rho L range : ℝ) (gate : range^2 ≤ L^2*(1-rho))
    (bad : 10*range^2>9*L^2) : rho < 1/10 := by
  by_contra! q
  nlinarith [mul_nonneg (sq_nonneg L) (sub_nonneg.mpr q)]

end Scale
#print axioms Scale.aligned
#print axioms Scale.hessian
#print axioms Scale.tangent
#print axioms Scale.determinant
#print axioms Scale.variationalCap
#print axioms Scale.lowerByTrace
#print axioms Scale.capViaEigenvalues
#print axioms Scale.heavyAtLeast
#print axioms Scale.lightDirection
#print axioms Scale.pinned
#print axioms Scale.origin
#print axioms Scale.stationary
#print axioms Scale.sexticSlope
#print axioms Scale.sexticMass
#print axioms Scale.fluxEnergy
#print axioms Scale.sharedNull
#print axioms Scale.gramArea
#print axioms Scale.paired
#print axioms Scale.flatRelax
#print axioms Scale.partialCap
#print axioms Scale.selector
