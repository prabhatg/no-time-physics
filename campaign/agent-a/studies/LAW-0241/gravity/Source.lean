import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Source
-- Comoving energies and derivatives in log a. j=power/H and d=drag/H.
theorem balance (r j d p df ds dr : ℝ)
    (hf : df = -j) (hs : ds = j - d - 3*p) (hr : dr = d - r)
    (hp : 0 ≤ p) (hR : 0 ≤ r) :
    df+ds+dr= -(3*p+r) ∧ df+ds+dr ≤ 0 := by
  constructor <;> linarith

theorem constraint (v f s r j d p l df ds dr dv dl : ℝ)
    (hv : v = f+s+r+l) (hf : df = -j) (hs : ds = j - d - 3*p)
    (hr : dr = d-r) (hl : dl = 3*l)
    (ha : dv-3*v = -(3*f+3*(s+p)+4*r)) :
    dv-(df+ds+dr+dl)=0 := by linarith

theorem transfer (x u v a b : ℝ) (hu : 0 ≤ u) (_hv : 0 ≤ v)
    (hE : v^2*(1+x^2)=1+(x*u)^2) (ha : a=u^2) (hb : b=v^2)
    (hlt : u ≤ 1) : a ≤ b ∧ b ≤ 1 := by
  rw [ha,hb]
  have h1 : 0 ≤ 1-u^2 := by nlinarith
  constructor
  · by_contra! gt
    nlinarith [mul_pos (show 0 < u^2-v^2 by linarith) (show 0 < 1+x^2 by nlinarith)]
  · by_contra! gt
    nlinarith [mul_pos (show 0 < v^2-1 by linarith) (show 0 < 1+x^2 by nlinarith),
      mul_nonneg (sq_nonneg x) h1]

theorem cumulative (b loss spent live k : ℝ)
    (h : live = b - spent) (hp : 0 ≤ live)
    (hd : k ≤ spent - loss) (hl : 0 ≤ loss) : k ≤ b := by linarith

#print axioms balance
#print axioms constraint
#print axioms transfer
#print axioms cumulative
end Source
