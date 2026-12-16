import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Filter Topology
namespace Response
theorem sameFloor (W : ℝ) (hw : 0 < W) (x y : ℕ → ℝ)
    (h : Tendsto x atTop (𝓝 0)) (k : Tendsto y atTop (𝓝 W)) :
    Tendsto (fun n => 1/y n - (1/W + (1-1/W)*x n)) atTop (𝓝 0) := by
  have h1 := (tendsto_const_nhds (x := 1/W)).add ((tendsto_const_nhds (x := 1-1/W)).mul h)
  simpa using ((tendsto_const_nhds (x := (1:ℝ))).div k hw.ne').sub h1

theorem threshold (W a p : ℝ) (hw : 0 < W) :
    p*a*W/4 ≤ 1 ↔ p*a/4 ≤ 1/W := by
  rw [le_div_iff₀ hw]
  ring_nf
theorem differs (C q x η : ℝ) (hf : 0 < 1-C*q*x)
    (h : C*q*x*x < η*(1-x)*(1-C*q*x)) :
    x/(1-C*q*x) < η+(1-η)*x := by
  rw [div_lt_iff₀ hf]
  nlinarith
theorem smooth (x y : ℝ) (hx : |x| ≤ 16) (hy : |y| ≤ 10) :
    x^2+y^2<400 := by
  have a := sq_le_sq.mpr (hx.trans (le_abs_self _))
  have b := sq_le_sq.mpr (hy.trans (le_abs_self _))
  nlinarith
theorem refill (q u t : ℝ) (hq : 0<q) (hu : 0<u) (ht : 0≤t) :
    t/(t+q) ≤ u/(u+q)+q/(u+q)^2*(t-u) := by
  have i : (0:ℝ)<t+q := by positivity
  have j : (0:ℝ)<u+q := by positivity
  rw [show u/(u+q)+q/(u+q)^2*(t-u)=(u*u+q*t)/(u+q)^2 by field_simp; ring, div_le_div_iff₀ i (pow_pos j 2)]
  nlinarith only [mul_nonneg (sq_nonneg (t-u)) hq.le]
#print axioms sameFloor
#print axioms threshold
#print axioms differs
#print axioms refill
end Response
