import Mathlib
namespace L437
theorem trit (x : ℝ) :
    (1-x)/3 + 1/3 + (1+x)/3 = 1 ∧ (1+x)/3 - (1-x)/3 = 2*x/3 := by
  constructor <;> ring

theorem feedback (a b : ℝ) :
    (a-b)*((a+b)/2) = (a^2-b^2)/2 := by ring

theorem optimum (r : ℝ) (hr : 0 < r) : 1 ≤ (r+1/r)/2 := by
  field_simp
  rw [le_div_iff₀ (by positivity : (0 : ℝ) < r * 2)]
  nlinarith [sq_nonneg (r-1)]

theorem dual (r : ℝ) : (r+1/r)/2 = (1/r+1/(1/r))/2 := by
  simp [add_comm]

theorem pair (S C U : ℝ) (hs : 0 < S) :
    U/(8*S)*(S*C) = U*C/8 := by
  field_simp <;> ring

theorem tradeoff (U C F : ℝ) (h : F^2 ≤ U*C) : F^2/8 ≤ U*C/8 := by linarith

theorem floor (r B : ℝ) (hr : 0 < r) (hb : 93 ≤ B) :
    80 < (9/10)* (999/1000) * ((r+1/r)/2) * B := by
  have a := optimum r hr
  have b := mul_le_mul_of_nonneg_right a (show 0 ≤ B by linarith)
  linarith

theorem spectral (k : ℝ) : k^3 - (k/2)^3 = (7/8)*k^3 := by ring

theorem cut (x : ℝ) : x / 16 > 45 ↔ x > 720 := by constructor <;> intro h <;> linarith

theorem rival (f : ℝ) (h : 1 ≤ f) (k : f ≤ 101/100) :
    f^2-(f^2+1)*(9/10)^2 < 0 := by nlinarith

theorem calibration (u : ℝ) : (u-15)^2-(u-80)^2 = 130*u-6175 := by ring
end L437

#print axioms L437.trit
#print axioms L437.feedback
#print axioms L437.optimum
#print axioms L437.dual
#print axioms L437.pair
#print axioms L437.tradeoff
#print axioms L437.floor
#print axioms L437.spectral
#print axioms L437.cut
#print axioms L437.rival
#print axioms L437.calibration
