import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
namespace Content
theorem suppression (f v n : ℝ) (h : 0≤1-f)
    (a : 24067/100000 ≤ v) (b : v+8*v*(1-f)≤n)
    (c : n≤838/1000) : 689/1000 < f := by
  nlinarith [mul_le_mul_of_nonneg_right a h]

theorem running (a c : ℝ) (ha : 0≤a) (hb : a≤62/10000) (hc : c≤100) :
    c*a < 689/1000 := by nlinarith

theorem scale (B x y : ℝ) (xp : 0<x) (yp : 0<y) (xy : x≤y)
    (h : B*x^2=2*y^2) : 2≤B := by
  have v : x^2≤y^2 := by nlinarith
  exact le_of_mul_le_mul_right (show 2*x^2 ≤ B*x^2 by linarith) (by nlinarith : 0<x^2)

theorem one (s d v n b : ℝ) (hs : 0≤s) (hd : 0≤d)
    (h : s+d-2*v=3*b) (hb : 1848/1000≤b) (he : b≤1849/1000)
    (hn : 44484*s+130117*d+240678*v≤1000000*n)
    (hp : 44485*s+130118*d+240679*v≥1000000*n)
    (a : 82054/100000 ≤ n) (c : n ≤ 82055/100000) : 0<v ∧ v<2 := by
  constructor <;> linarith

#print axioms suppression
#print axioms running
#print axioms scale
#print axioms one
end Content
