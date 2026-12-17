import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace TraceFloor
-- For a positive mass-shell measure store the integrated nonnegative
-- square (m/E - t)^2 E as a family of inequalities for all real t.
inductive Shell : ℝ → ℝ → ℝ → Prop
  | empty : Shell 0 0 0
  | bin {e n r E m q w : ℝ} (p : Shell e n r)
      (pos : 0 < E) (mass : E*q=m^2) (wt : 0 ≤ w) :
      Shell (e+w*E) (n+w*m) (r+w*q)
  | extra {e n r b c : ℝ} (p : Shell e n r) (energy : 0≤b) (trace : 0≤c) :
      Shell (e+b) n (r+c)

theorem squares {e n r : ℝ} (p : Shell e n r) (t : ℝ) :
    0 ≤ r-2*t*n+t^2*e := by
  induction p with
  | empty => simp
  | @bin e n r E m q w _ pos mass wt ih =>
    have h : 0 ≤ q-2*t*m+t^2*E := by
      apply nonneg_of_mul_nonneg_right _ pos
      nlinarith [sq_nonneg (m-t*E)]
    linear_combination ih + w*h
  | @extra e n r b c _ hb hc ih =>
    linear_combination ih + hc + t^2*hb

theorem floor {e n r : ℝ} (p : Shell e n r) (he : 0 < e) : n^2 ≤ e*r := by
  have f := squares p (n/e)
  have a := div_mul_cancel₀ n he.ne'
  have b := mul_nonneg f he.le
  linear_combination b + ((n/e)*e - n)*a

-- x = a²-1, h = sqrt S, v = S', w = (u²)'.
-- E and R are total energy and trace scaled by a⁴/rho_i.
-- n = J a u, R = 2a²v.  B = J²u².
theorem drift (e n r a v B : ℝ) (p : Shell e n r) (he : 0 < e)
    (ha : 0<a) (scale : n^2 = a^2*B) (rate : r=2*a^2*v) :
    B ≤ 2*e*v := by
  have f := floor p he
  rw [scale,rate] at f
  apply le_of_mul_le_mul_left _ (show 0<a^2 by positivity)
  linarith

theorem barrier (h e v w j u g : ℝ) (hh : 0<h) (hg : 0<g)
    (root : h^2=e) (stress : j^2*u ≤ 2*e*v) (loss : -g*u ≤ h*w) :
    0 ≤ 6*g*h*v+3*j^2*w := by
  apply nonneg_of_mul_nonneg_right _ hh
  rw [← root] at stress
  linear_combination 3*g*stress + 3*j^2*loss

-- z is the entropy conversion. D is the early radiation ceiling.
theorem endpoint (z zmin V A D : ℝ) (a : 0<A) (d : 0≤D) (b : 0<zmin)
    (c : zmin≤z) (radiation : A*(1-V)≤D*z*V) :
    zmin*A ≤ (z*V)*(A+D*zmin) := by
  have hz := lt_of_lt_of_le b c
  have hv : 0≤V := by
    by_contra! f
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (mul_nonneg d hz.le) f.le]
  linear_combination zmin*radiation + A*V*c
end TraceFloor
#print axioms TraceFloor.squares
#print axioms TraceFloor.floor
#print axioms TraceFloor.drift
#print axioms TraceFloor.barrier
#print axioms TraceFloor.endpoint
