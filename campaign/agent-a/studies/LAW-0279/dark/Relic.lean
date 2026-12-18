import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Relic
-- Common compact-momentum angular factor
theorem bound (u a b : ℝ) (h : a^2 + b^2 ≤ 1) (k : u^2 ≤ a^2 + b^2) :
    -1 ≤ u ∧ u ≤ 1 := by constructor <;> nlinarith

theorem spin (x y : ℝ) (hx : x^2 ≤ 1) (hy : y^2 ≤ 1) :
    (1-x^2)*(1-y^2) + x^2*y^2 ≤ 1 := by
  nlinarith [mul_nonneg (sq_nonneg x) (show 0 ≤ 1-y^2 by linarith),
            mul_nonneg (sq_nonneg y) (show 0 ≤ 1-x^2 by linarith)]

theorem pair_budget (j q e m : ℝ) (h : 0<m) (eq : 2*m*q=e) :
    q ≤ j ↔ e ≤ 2*m*j := by
  constructor
  · intro hq; nlinarith
  · intro he; by_contra! hq; nlinarith

theorem recoil (r c d p : ℝ) (hd : d ≤ (1+r)*r^2/2)
    (hc : 0<c) (h : c*p ≤ d) : p ≤ (1+r)*r^2/(2*c) := by
  rw [le_div_iff₀ (by positivity : 0<2*c)]
  nlinarith

theorem phase (r s m t : ℝ) (hm : 0<m) (hs : 0<s)
    (hk : s*m*r = t) : r=t/(s*m) := by
  rw [eq_div_iff (by positivity : s*m ≠ 0)]
  nlinarith

theorem redshift (e q n H : ℝ) :
    n*(-3*H*e - H*q) = -3*H*(n*e+n*q/3) := by ring

end Relic
#print axioms Relic.bound
#print axioms Relic.spin
#print axioms Relic.pair_budget
#print axioms Relic.recoil
#print axioms Relic.phase
#print axioms Relic.redshift
