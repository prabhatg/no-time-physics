import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace Turn

-- A very short non-collinear turn cannot occur for b<=2.
theorem ends (x y s : ℝ) (n : ℤ) (hx : 1 ≤ x) (hy : 1 ≤ y) (cy : y ≤ 2)
    (hs : 0 < s) (h : x*y*s=2*(n:ℝ)) :
    1 ≤ n ∧ 1 ≤ x*s := by
  have e : 0 < (n:ℝ) := by nlinarith [show 0 < x*y*s by positivity]
  have en : (0:ℤ) < n := by exact_mod_cast e
  have en' : 1 ≤ n := en
  have r : (1:ℝ) ≤ n := by exact_mod_cast en'
  constructor
  · exact en'
  · nlinarith [mul_le_mul_of_nonneg_left cy (show 0 ≤ x*s by positivity)]

theorem triple (x y s t c : ℝ) (n : ℤ)
    (a : 1 ≤ x*s) (b : 1 ≤ y*t) (hx : 1 ≤ x) (hy : 1 ≤ y)
    (cx : x ≤ 2) (cy : y ≤ 2) (hs : s ≤ 54/100) (ht : t ≤ 54/100)
    (lo : 5/4 ≤ c) (hi : c ≤ 132/100) (h : x*y*c=2*(n:ℝ)) : False := by
  have p : 50/27 ≤ x := by nlinarith
  have q : 50/27 ≤ y := by nlinarith
  have l := mul_le_mul p q (by norm_num) (by linarith)
  have u := mul_le_mul cx cy (by linarith) (by norm_num)
  have h1 : (2:ℝ) < n := by nlinarith [mul_le_mul l lo (by norm_num) (by positivity)]
  have h2 : (n:ℝ) < 3 := by nlinarith [mul_le_mul u hi (by linarith) (by norm_num)]
  have t1 : (2:ℤ) < n := by exact_mod_cast h1
  have t2 : n < 3 := by exact_mod_cast h2
  exact (not_lt_of_ge (show 3 ≤ n from t1)) t2

theorem cancel (b0 b1 b3 b4 s t u v : ℝ) (a b c d : ℤ)
    (p : 0<b0) (q : 0<b1) (r : 0<b3) (w : 0<b4)
    (h1 : b0*b3*s = 2*(a:ℝ)) (h2 : b1*b4*t = 2*(b:ℝ))
    (h3 : b1*b3*u = 2*(c:ℝ)) (h4 : b0*b4*v = 2*(d:ℝ)) :
    s*t/(u*v) = ((a*b/(c*(d:ℚ)):ℚ):ℝ) := by
  push_cast
  have j1 : (a:ℝ) = b0*b3*s/2 := by linarith
  have j2 : (b:ℝ) = b1*b4*t/2 := by linarith
  have j3 : (c:ℝ) = b1*b3*u/2 := by linarith
  have j4 : (d:ℝ) = b0*b4*v/2 := by linarith
  rw [j1,j2,j3,j4]
  have h : b0*b3*s/2*(b1*b4*t/2) = (b0*b1*b3*b4/4)*(s*t) := by ring
  have k : b1*b3*u/2*(b0*b4*v/2) = (b0*b1*b3*b4/4)*(u*v) := by ring
  rw [h,k,mul_div_mul_left _ _ (by positivity)]

theorem fourth (s t u v : ℝ) (n : ℤ)
    (ls : 155/100 ≤ s) (lt : 155/100 ≤ t)
    (hs : s ≤ 16/10) (ht : t ≤ 16/10)
    (lu : 51/100 ≤ u) (lv : 335/100 ≤ v)
    (hu : u ≤ 54/100) (hv : v ≤ 345/100)
    (h : (n:ℝ)*(s*t)=9*(u*v)) : False := by
  have l := mul_le_mul ls lt (by norm_num) (by linarith)
  have r := mul_le_mul hs ht (by linarith) (by norm_num)
  have a := mul_le_mul lu lv (by norm_num) (by linarith)
  have b := mul_le_mul hu hv (by linarith) (by norm_num)
  have nl : (6:ℝ) < n := by
    by_contra! e
    nlinarith [mul_le_mul_of_nonneg_right e (show 0 ≤ s*t by linarith)]
  have nr : (n:ℝ) < 7 := by
    by_contra! e
    nlinarith [mul_le_mul_of_nonneg_right e (show 0 ≤ s*t by linarith)]
  have t1 : (6:ℤ) < n := by exact_mod_cast nl
  have t2 : n < 7 := by exact_mod_cast nr
  exact (not_lt_of_ge (show 7 ≤ n from t1)) t2

theorem contamination (error : ℝ)
    (h : |error| ≤ (1+(53:ℝ)/400)^3-1) : -1+error < -(54:ℝ)/100 := by
  linarith [(abs_le.mp h).2]

#print axioms ends
#print axioms triple
#print axioms cancel
#print axioms fourth
#print axioms contamination
end Turn
