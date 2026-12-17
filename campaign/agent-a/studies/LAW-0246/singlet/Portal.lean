import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Portal

-- r and v are radiation and vacuum energy. u is scalar velocity.
theorem ledger (r v H dr dv u du q m : ℝ)
    (hr : dr + 4*H*r = -dv)
    (hu : du + 3*H*u + m^2*q = 4*v) :
    dr + dv + 3*H*((r+v)+(r/3-v)) = 0 ∧
    u*du + m^2*q*u + 3*H*u^2 = 4*v*u := by
  constructor
  · linarith
  · rw [← hu]
    ring

theorem projection (M m s d c t : ℝ) (h : M ≠ 0) (k : m ≠ 0) :
    3*M^2*m^2/4 * ((d*c/(3*M^2*m^2))^2 + (d*t/(3*M^2*m^2))^2) / s =
    d^2*(c^2+t^2)/(12*M^2*m^2*s) := by
  by_cases hs : s = 0
  · simp [hs]
  · field_simp
    ring

theorem residual (x y u v : ℝ) (h : u^2 + v^2 < x^2 + y^2) :
    0 < (x+u)^2 + (y+v)^2 := by
  by_contra! bad
  have a : x+u = 0 := by nlinarith [sq_nonneg (x+u), sq_nonneg (y+v)]
  have b : y+v = 0 := by nlinarith [sq_nonneg (x+u), sq_nonneg (y+v)]
  rw [show x = -u by linarith, show y = -v by linarith] at h
  nlinarith

#print axioms ledger
#print axioms projection
#print axioms residual
end Portal
