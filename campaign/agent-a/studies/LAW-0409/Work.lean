import Mathlib

namespace L409
theorem index : 8 + 2 * 35 + 1 = 79 ∧ (79 : ℕ) < 152 ∧
    (152 - 79 : ℚ) / 6 = 73/6 := by norm_num

-- Complementary minors of a diagonal charged matrix, divided by t.
theorem pair (e u t : ℝ) (h : t ≠ 0) :
    u*t/t = u ∧ e*t/t = e ∧ t*(e*u/t) = e*u := by
  exact ⟨mul_div_cancel_right₀ _ h, mul_div_cancel_right₀ _ h, mul_div_cancel₀ _ h⟩

theorem lock (e u t : ℝ) (h : t ≠ 0) :
    e*u = u*e ∧ u*e = t*(e*u/t) := by
  constructor
  · ring
  · rw [mul_div_cancel₀ _ h]; ring

-- Integrate out n by its stationary equation, not the exact light eigenvalue.
theorem stationary (M d x n : ℝ) (h : M ≠ 0) (s : M*n+d*x=0) :
    M*n^2+2*d*x*n = -(d^2/M)*x^2 := by
  have p : n = -(d*x)/M := by
    apply (eq_div_iff h).2
    nlinarith
  rw [p]
  field_simp
  <;> ring

theorem schur (d M : ℝ) (h : M ≠ 0) : d*(1/M)*d = d^2/M := by
  field_simp
  <;> ring

theorem project (a b p q : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hs : p+q ≤ 1) :
    p*(1-p)*|a-b| ≤ (1-p)*a+(1-q)*b := by
  have hr : p ≤ 1 := by linarith
  have hq' : q ≤ 1 := by linarith
  have up : p*(1-p) ≤ 1-p := by nlinarith [sq_nonneg (1-p)]
  have uq : p*(1-p) ≤ 1-q := by nlinarith [sq_nonneg p]
  calc
    _ ≤ p*(1-p)*(a+b) := by
      apply mul_le_mul_of_nonneg_left _ (mul_nonneg hp (sub_nonneg.mpr hr))
      exact abs_le.mpr (by constructor <;> linarith)
    _ ≤ _ := by
      rw [mul_add]
      exact add_le_add (mul_le_mul_of_nonneg_right up ha) (mul_le_mul_of_nonneg_right uq hb)

theorem scaling (a b p k : ℝ) :
    p*(1-p)*|k^4*a-k^4*b| = k^4*(p*(1-p)*|a-b|) := by
  rw [← mul_sub, abs_mul, abs_of_nonneg (show 0 ≤ k^4 by positivity)]
  ring

theorem charge (r d : ℚ) (h : 2*(3*r-3*d)=0) : r=d := by linarith

#print axioms index
#print axioms pair
#print axioms lock
#print axioms stationary
#print axioms schur
#print axioms project
#print axioms scaling
#print axioms charge
end L409
