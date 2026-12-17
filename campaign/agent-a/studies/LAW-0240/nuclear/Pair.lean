import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pair

-- t = ∥∇ψ∥², x = ⟨1/r⟩, h = 2μ, v = expectation of potential.
theorem envelope (t x h v a E : ℝ) (ht : x^2 ≤ t)
    (hh : 0 < h) (hv : -a*x ≤ v) (he : E*h = t + h*v) :
    -(h*a^2) ≤ 4*E := by
  apply le_of_mul_le_mul_left _ hh
  nlinarith [sq_nonneg (2*x-h*a), mul_le_mul_of_nonneg_left hv hh.le]

theorem scalarAlone (t h v E u : ℝ) (ht : 0 ≤ t) (hh : 0 < h)
    (hv : -u*t ≤ h*v) (hu : u ≤ 1) (he : E*h = t + h*v) : 0 ≤ E := by
  apply le_of_mul_le_mul_right _ hh
  nlinarith [mul_le_mul_of_nonneg_right hu ht]

-- Coherent and unpolarized data admit precisely these two triplet branches.
theorem twoBranches (a b f d : ℝ)
    (hf : 3*a + b = 2*f) (hs : 3*a^2 + b^2 = f^2+12*d^2) :
    2*a=f+2*d ∨ 2*a=f-2*d := by
  have h : (2*a-f-2*d)*(2*a-f+2*d)=0 := by
    rw [show b=2*f-3*a by linarith] at hs
    linarith
  rcases mul_eq_zero.mp h with p|p
  · left; linarith
  · right; linarith

-- Threshold O(k²) expansion of the phase derivative uses this coefficient.
theorem tailPolynomial (a b r : ℝ) :
    (1+a*r)*(b-r/2-a*r^2/6)=b+(a*b-1/2)*r-2*a*r^2/3-a^2*r^3/6 := by ring

theorem noTruncatedPole (a r k : ℝ) (ha : 0 < a) (hr : a < 2*r)
    (hp : 2*a*k = 2 + a*r*k^2) : False := by
  have m : a*(r*k-1)^2 = a-2*r := by
    linarith [congrArg (fun x : ℝ => x*r) hp]
  linarith [mul_nonneg ha.le (sq_nonneg (r*k-1))]

-- Rescaling all energies by l leaves the data in mass units invariant.
theorem similarity (l a b m E : ℝ) (h : l*b=a) :
    2*(l*m)*(l*E)*b^2=2*m*E*a^2 := by rw [← h]; ring

#print axioms envelope
#print axioms scalarAlone
#print axioms twoBranches
#print axioms tailPolynomial
#print axioms noTruncatedPole
#print axioms similarity
end Pair
