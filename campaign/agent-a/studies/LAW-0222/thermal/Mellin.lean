import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology MeasureTheory Set
namespace Mellin

noncomputable def y (t p : ℝ) := p/√(p^2+t)

theorem dy (t p : ℝ) (ht : 0<t) :
    HasDerivAt (y t) (t / (√(p^2+t))^3) p := by
  have h : 0 < p^2+t := by positivity
  have d := hasDerivAt_id' p
  have sq : HasDerivAt (fun z : ℝ => √(z^2+t)) (p/√(p^2+t)) p := by
    simp_rw [Real.sqrt_eq_rpow]
    convert ((d.pow 2).add_const t).rpow_const (p:=(1:ℝ)/2) (Or.inl h.ne') using 1
    rw [show (1:ℝ)/2-1= -(1/2) by ring, Real.rpow_neg h.le]
    ring
  unfold y
  convert d.div sq (Real.sqrt_pos.mpr h).ne' using 1
  field_simp
  rw [pow_succ _ 2, Real.sq_sqrt h.le]
  ring

theorem asym (t : ℝ) :
    Tendsto (y t) atTop (𝓝 1) := by
  have z : Tendsto (fun p : ℝ => t/p^2) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop (by decide : 2 ≠ 0))
  have h := ((z.const_add 1).sqrt).inv₀ (by norm_num)
  simp only [add_zero, Real.sqrt_one, inv_one] at h
  apply h.congr'
  filter_upwards [eventually_gt_atTop (0:ℝ)] with p hp
  rw [show 1+t/p^2=(p^2+t)/p^2 by field_simp, Real.sqrt_div' (p^2+t) (show 0 ≤ p^2 by positivity),
    Real.sqrt_sq hp.le, inv_div]
  rfl

theorem radial (t : ℝ) (ht : 0<t) :
    Tendsto (fun b => ∫ p in (0:ℝ)..b, p^2 / (√(p^2+t))^7) atTop (𝓝 (2/(15*t^2))) := by
  let f := fun p => ((y t p)^3/3-(y t p)^5/5)/t^2
  have d : ∀ p, HasDerivAt f (p^2 / (√(p^2+t))^7) p := by
    intro p
    have h := dy t p ht
    convert ((((h.pow 3).div_const 3).sub ((h.pow 5).div_const 5)).div_const (t^2)) using 1
    unfold y
    have m : 0 < p^2+t := by positivity
    field_simp
    ring_nf
    rw [show (√(p^2+t))^14 = ((√(p^2+t))^2)^7 by ring, show (√(p^2+t))^10 = ((√(p^2+t))^2)^5 by ring, Real.sq_sqrt m.le]
    ring
  have z := asym t
  have l : Tendsto f atTop (𝓝 ((1^3/3-1^5/5)/t^2)) :=
    (((z.pow 3).div_const 3).sub ((z.pow 5).div_const 5)).div_const _
  have k : Continuous (fun p : ℝ => p^2 / (√(p^2+t))^7) := by
    apply Continuous.div (by fun_prop) (by fun_prop)
    intro p
    positivity
  have m : (1^3/3-1^5/5)/t^2 = 2/(15*t^2) := by ring
  rw [m] at l
  apply l.congr'
  filter_upwards with b
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun p _ => d p) (k.intervalIntegrable _ _)]
  simp [f,y]
#print axioms radial
end Mellin
