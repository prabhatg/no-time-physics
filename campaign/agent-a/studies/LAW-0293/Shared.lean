import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Shared

-- Only concavity on chords from zero is used.
def Chord (w : ℝ → ℝ) : Prop :=
  ∀ x y : ℝ, 0≤x → x≤y → x*w y≤y*w x

theorem sumRule (w : ℝ → ℝ) (h : Chord w) (x y : ℝ) (hx : 0<x) (hy : 0<y) :
    w (x+y)≤w x+w y := by
  apply le_of_mul_le_mul_left _ (show 0<x+y by positivity)
  linarith [h x (x+y) hx.le (by linarith),h y (x+y) hy.le (by linarith)]

theorem triangle (w : ℝ → ℝ) (h : Chord w) (x y k : ℝ) (hx : 0<x) (hy : 0<y)
    (hk : k≤x+y) (mono : Monotone w) : w k≤w x+w y :=
  (mono hk).trans (sumRule w h x y hx hy)

theorem strictSplit (w : ℝ → ℝ) (x y k : ℝ) (hx : 0<x) (hy : 0<y)
    (a : x*w (x+y)<(x+y)*w x) (b : y*w (x+y)≤(x+y)*w y)
    (c : w k≤w (x+y)) : w k<w x+w y := by
  apply lt_of_mul_lt_mul_left _ (show 0≤x+y by positivity)
  linarith [mul_le_mul_of_nonneg_left c (show 0≤x+y by positivity)]

theorem rationalChord (u x y : ℝ) (hu : 0<u) (hx : 0<x) (hy : x<y) :
    x*(y*(1-y^2/(2*(u+y^2)))) < y*(x*(1-x^2/(2*(u+x^2)))) := by
  have hp : 0<y := by linarith
  have h : 0<u*x*y*(y-x)*(y+x) := by
    have := sub_pos.mpr hy
    positivity
  field_simp
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [h]

theorem massGap (e m x : ℝ) (he : 0<e) (hm : 0<m) (h : e^2=m^2+x^2) :
    x<e := by nlinarith

theorem conversion (k x y e f : ℝ) (a : k≤x+y) (b : x<e) (c : y<f) :
    k<e+f := by linarith

theorem cherenkov (p x y e f : ℝ) (hp : 0≤p) (hy : 0<y)
    (h : p≤x+y) (hf : x<f) (he : e^2-f^2=p^2-x^2) :
    e<f+y := by
  have h1 := mul_self_le_mul_self hp h
  have h2 := mul_lt_mul_of_pos_right hf hy
  by_cases hn : 0≤f+y
  · by_contra! hc
    nlinarith [mul_self_le_mul_self hn hc]
  · linarith

theorem three (p x y z r e f g : ℝ) (hp : 0≤p) (hy : y< f) (hz : z<g)
    (h : p≤x+y+z) (hf : x<r) (he : e^2-r^2=p^2-x^2) (hp2 : 0<f+g) :
    e<r+f+g := by
  linarith [cherenkov p x (f+g) e r hp hp2 (by linarith) hf he]

theorem threshold (k a b d : ℝ) :
    k+d≥a+b ↔ d≥a+b-k := by constructor <;> intro h <;> linarith

theorem mismatch (u a b : ℝ) (hu : 0<u) :
    u*(a*(1-3*u)-b)>0 ↔ b<a*(1-3*u) := by
  exact (mul_pos_iff_of_pos_left hu).trans sub_pos

theorem maximum (u a b : ℝ) :
    12*a*(u*(a*(1-3*u)-b))≤(a-b)^2 := by
  nlinarith only [sq_nonneg (6*a*u-(a-b))]

theorem universal (a u : ℝ) (ha : 0<a) (hu : 0<u) :
    u*(a*(1-3*u)-a)<0 := by
  nlinarith only [mul_pos ha (sq_pos_of_pos hu)]

theorem coneSpeed (u s : ℝ) (hu : 0<u) (hs : 0≤s) :
    0<2*u^2+u*s+s^2 ∧ 2*u^2+u*s+s^2≤2*(u+s)^2 := by
  constructor <;> nlinarith

theorem loop (j : ℝ) : (-5/3)*j-(-11/3)*j=2*j := by ring

theorem angular (x : ℝ) :
    ((-5/4+5/8+(5/3-6*x)+5)-(-5/4-15/8+3) : ℝ) = 37/6-6*x := by ring
end Shared
#print axioms Shared.sumRule
#print axioms Shared.triangle
#print axioms Shared.strictSplit
#print axioms Shared.rationalChord
#print axioms Shared.massGap
#print axioms Shared.conversion
#print axioms Shared.cherenkov
#print axioms Shared.three
#print axioms Shared.threshold
#print axioms Shared.mismatch
#print axioms Shared.maximum
#print axioms Shared.universal
#print axioms Shared.coneSpeed
#print axioms Shared.loop
#print axioms Shared.angular
