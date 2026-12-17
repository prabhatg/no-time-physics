import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Wave

theorem split (y v p w r s h : ℝ) :
    (r-y-3*h*v)+(s-p-3*h*w) = (r+s)-(y+p)-3*h*(v+w) := by ring

theorem cross (y v p w h : ℝ) :
    (y+p)^2 + (v+w)^2 + 3*h*(y+p)*(v+w) =
    y^2+v^2+3*h*y*v + (p^2+w^2+3*h*p*w) + (2*(y*p+v*w)+3*h*(y*w+v*p)) := by ring

theorem cubic (p v F h : ℝ) (hp : |p| ≤ 1/1000) (hf : |F| ≤ 1/1000)
    (hh : |h| ≤ 1/3000) :
    |3*h*p*v - (p/2+3*F/4)*p^2| ≤ (p^2+v^2)/500 := by
  have hm : |p*v| ≤ (p^2+v^2)/2 := by
    apply abs_le.mpr
    constructor <;> nlinarith [sq_nonneg (p+v),sq_nonneg (p-v)]
  have hb : |p/2+3*F/4| ≤ 1/800 := by
    apply abs_le.mpr
    constructor <;> linarith [(abs_le.mp hp).1,(abs_le.mp hp).2,(abs_le.mp hf).1,(abs_le.mp hf).2]
  have h1 := mul_le_mul hh hm (abs_nonneg _) (by norm_num)
  have h2 := mul_le_mul_of_nonneg_right hb (sq_nonneg p)
  rw [← abs_mul] at h1
  rw [← abs_of_nonneg (sq_nonneg p),← abs_mul,abs_of_nonneg (sq_nonneg p)] at h2
  apply abs_le.mpr
  constructor <;> nlinarith [(abs_le.mp h1).1,(abs_le.mp h1).2,(abs_le.mp h2).1,(abs_le.mp h2).2,
    sq_nonneg p, sq_nonneg v]

theorem radial (r c : ℝ) (hr : 0 ≤ r) (hl : 9969/10000*r^2 ≤ c)
    (hu : c ≤ 10031/10000*r^2) (a : 99/100 ≤ c) (b : c ≤ 101/100) :
    |r-1| ≤ 7/1000 := by
  apply abs_le.mpr
  constructor
  · by_contra! hx
    nlinarith [sq_nonneg (r-1.007)]
  · by_contra! hx
    nlinarith [sq_nonneg (r-1.007)]

theorem displacement (a b c d : ℝ) (h : a ≤ b+c+d)
    (hb : b ≤ 14/1000) (hc : c ≤ 2/100) (hd : d ≤ 7/1000) :
    a < 43/1000 := by linarith

end Wave
#print axioms Wave.split
#print axioms Wave.cross
#print axioms Wave.cubic
#print axioms Wave.radial
#print axioms Wave.displacement
