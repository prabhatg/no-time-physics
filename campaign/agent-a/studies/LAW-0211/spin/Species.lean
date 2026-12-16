import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
namespace Scalar
theorem current (e f p q m : ℝ) (hp : e^2 = p^2+m^2) (hq : f^2 = q^2+m^2) :
    (e-f)*(e+f) = p^2-q^2 := by nlinarith
theorem annulus (p q e f a b k : ℝ) (hp : 0 < p) (hq : 0 < q)
    (ha : 0 < a) (hb : 0 < b) (hk : 0 < k)
    (hl : p+q ≤ e+f) (hm : e*f ≤ a*(p*q)) (hn : k ≤ b*(p+q)^2) :
    (4*e*f)*k ≤ (4*a*b)*(p*q)*(e+f)^2 := by
  have hs : (p+q)^2 ≤ (e+f)^2 := by nlinarith
  have hw := mul_le_mul_of_nonneg_left hs hb.le
  calc
    _ = 4*(e*f)*k := by ring
    _ ≤ 4*(a*(p*q))*(b*(e+f)^2) :=
      mul_le_mul (mul_le_mul_of_nonneg_left hm (by norm_num)) (hn.trans hw) hk.le (by positivity)
    _ = _ := by ring
theorem angular (p q c : ℝ) (hc : -1 ≤ c) :
    2*p*q*(1-c^2) ≤ (1+c)*(p^2+q^2-2*p*q*c) := by
  nlinarith only [mul_nonneg (show 0 ≤ 1+c by linarith) (sq_nonneg (p-q))]
#print axioms current
#print axioms annulus
#print axioms angular
end Scalar
