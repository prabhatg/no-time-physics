import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace CurrentCuts

-- Strip g² T(R)/(8π), where T counts one member of the conjugate pair.
-- r, t are the ratios of squared masses to the timelike invariant.
-- b and c are the two equal-particle velocities; d is mixed phase space.
noncomputable def vec (r t b c : ℝ) := (2*(1+2*r)*b+(1-4*t)*c)/3
def gau (r t d u : ℝ) := u*d*(1+r-t)
def aux (c : ℝ) := c

theorem equalCuts (r b : ℝ) :
    vec r r b b=b ∧ gau r r b 1=b ∧ aux b=b := by
  unfold vec gau aux
  constructor
  · ring
  constructor <;> ring

theorem fermionWindow (r t b u : ℝ) (hr : 0≤r) (hb : 0<b) :
    0 < vec r t b 0 ∧ gau r t 0 u=0 ∧ aux 0=0 := by
  unfold vec gau aux
  constructor
  · nlinarith [mul_nonneg hr hb.le]
  constructor <;> ring

theorem gap (r t b c : ℝ) :
    3*(vec r t b c - aux c) = 2*((1+2*r)*b-(1+2*t)*c) := by
  unfold vec aux
  ring

theorem factored (r t b c : ℝ) (hb : b^2 = 1-4*r) (hc : c^2 = 1-4*t) :
    ((1+2*r)*b)^2 - ((1+2*t)*c)^2 =
      (t-r)*(12*(t+r)+16*(t^2+t*r+r^2)) := by
  rw [mul_pow, mul_pow, hb, hc]
  ring

theorem fixedMass (r t b c : ℝ) (hr : 0<r) (ht : 0≤t)
    (hb : b^2 = 1-4*r) (hc : c^2 = 1-4*t)
    (h : vec r t b c = aux c) : t=r := by
  have he : (1+2*r)*b=(1+2*t)*c := by linarith [gap r t b c]
  have hp : 0<12*(t+r)+16*(t^2+t*r+r^2) := by positivity
  have hz := factored r t b c hb hc
  rw [he,sub_self] at hz
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz.symm).resolve_right hp.ne')

theorem fixedVertex (r b u : ℝ) (hb : 0<b)
    (h : gau r r b u = aux b) : u=1 := by
  unfold gau aux at h
  have h1 : (u-1)*b=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_right hb.ne')

end CurrentCuts
#print axioms CurrentCuts.equalCuts
#print axioms CurrentCuts.fermionWindow
#print axioms CurrentCuts.gap
#print axioms CurrentCuts.factored
#print axioms CurrentCuts.fixedMass
#print axioms CurrentCuts.fixedVertex
