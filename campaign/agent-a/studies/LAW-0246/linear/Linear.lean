import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Onset
open Real

-- n = log(a/a_initial). The exact drift for zero restoring term.
noncomputable def drift (d n : ℝ) := d*(n-1+exp (-n))
noncomputable def speed (d n : ℝ) := d*(1-exp (-n))

theorem driftRest (d : ℝ) : drift d 0 = 0 ∧ speed d 0 = 0 := by
  simp [drift, speed]

theorem driftODE (d n : ℝ) :
    HasDerivAt (drift d) (speed d n) n ∧
    HasDerivAt (speed d) (d - speed d n) n := by
  have e := ((hasDerivAt_id' n).neg).exp
  constructor
  · unfold drift speed
    convert ((((hasDerivAt_id' n).sub_const 1).add e).const_mul d) using 1
    ring
  · unfold speed
    convert ((e.const_sub 1).const_mul d) using 1
    ring

theorem driftBound (d n : ℝ) (hd : 0 ≤ d) (hn : 0 ≤ n) :
    d*(n-1) ≤ drift d n ∧ drift d n ≤ d*n := by
  have hl := mul_nonneg hd (exp_pos (-n)).le
  have hu := mul_le_mul_of_nonneg_left (exp_le_one_iff.mpr (neg_nonpos.mpr hn)) hd
  unfold drift
  constructor <;> linarith

-- Coefficient derivatives with p = 1/W. The hypotheses encode both ODEs.
theorem projection (y z u v p : ℝ → ℝ) (x D f : ℝ)
    (hy : HasDerivAt y (z x) x) (hz : HasDerivAt z (-D*z x-y x+f) x)
    (hu : HasDerivAt u (v x) x) (hv : HasDerivAt v (-D*v x-u x) x)
    (hp : HasDerivAt p (D*p x) x) :
    HasDerivAt (fun t => p t*(u t*z t-v t*y t)) (p x*u x*f) x := by
  convert hp.mul ((hu.mul hz).sub (hv.mul hy)) using 1
  ring

theorem norm (a b c s : ℝ) (h : c^2+s^2=1) :
    (a*c+b*s)^2+(-a*s+b*c)^2=a^2+b^2 := by
  calc
    _ = (a^2+b^2)*(c^2+s^2) := by ring
    _ = _ := by rw [h, mul_one]

-- Initial displacement q changes the late pair by (u,v) q.
theorem floor (a b u v q : ℝ) :
    (u^2+v^2)*((a+q*u)^2+(b+q*v)^2) =
      (u*b-v*a)^2+(u*a+v*b+q*(u^2+v^2))^2 := by ring

theorem attained (a b u v : ℝ) (h : u^2+v^2 ≠ 0) :
    ∃ q : ℝ, ∀ r : ℝ, (a+q*u)^2+(b+q*v)^2 ≤ (a+r*u)^2+(b+r*v)^2 := by
  refine ⟨-(u*a+v*b)/(u^2+v^2), fun r => ?_⟩
  have hp : 0 < u^2+v^2 := lt_of_le_of_ne (add_nonneg (sq_nonneg u) (sq_nonneg v)) (Ne.symm h)
  apply le_of_mul_le_mul_left _ hp
  rw [floor, floor, div_mul_cancel₀ _ h]
  linarith [sq_nonneg (u*a+v*b+r*(u^2+v^2))]

open Filter

-- For the scaled readouts, the real Bessel pair approaches an orthogonal
-- matrix times a fixed normalization. This suffices even as phase diverges.
theorem amplitude (y z c s A B : ℝ → ℝ) (a b k : ℝ)
    (h : ∀ t, c t ^ 2 + s t ^ 2 = 1)
    (hy : ∀ t, y t = k*(A t*c t+B t*s t))
    (hz : ∀ t, z t = k*(-A t*s t+B t*c t))
    (ha : Tendsto A atTop (nhds a)) (hb : Tendsto B atTop (nhds b)) :
    Tendsto (fun t => y t^2+z t^2) atTop (nhds (k^2*(a^2+b^2))) := by
  have he : (fun t => y t^2+z t^2) = (fun t => k^2*(A t^2+B t^2)) := by
    funext t
    rw [hy, hz, mul_pow, mul_pow, ← mul_add, norm _ _ _ _ (h t)]
  rw [he]
  exact tendsto_const_nhds.mul ((ha.pow 2).add (hb.pow 2))

#print axioms amplitude
#print axioms driftRest
#print axioms driftODE
#print axioms driftBound
#print axioms projection
#print axioms norm
#print axioms floor
#print axioms attained

end Onset
