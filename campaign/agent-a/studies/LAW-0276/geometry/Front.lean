import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Front
-- Differentiated light-front average identity at the upper endpoint.
theorem tangent (a b d s t : ℝ) (hb : 0 < b) (ha : 0 < a)
    (eq : b^2 = a*(b+(t-s)*d)) :
    1/a = 1/b - (s-t)*d / b^2 := by
  field_simp
  nlinarith

-- Subtracting from a normalized unit step has uniform relative error e.
theorem price (r e f : ℝ) (hr : 0 < r)
    (h : r*(1-e) ≤ f) (hu : f ≤ 1+e) :
    (r-1)/(r+1) ≤ e := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith

-- Derivative from the interior must agree with the diagonal derivative.
theorem singleEndpoint (p d : ℝ) (symm : 2*p=d) (flat : p=0) : d=0 := by
  linarith

-- The dS numerator (in rescaled coordinates) cancels the metric factors.
theorem deSitter (s t H a b : ℝ)
    (hs : -H*s*a = 1) (ht : -H*t*b = 1) :
    H^2*s*t*a*b = 1 := by
  calc
    H^2*s*t*a*b = (-H*s*a)*(-H*t*b) := by ring
    _ = 1 := by rw [hs,ht]; ring
end Front
#print axioms Front.tangent
#print axioms Front.price
#print axioms Front.singleEndpoint
#print axioms Front.deSitter
