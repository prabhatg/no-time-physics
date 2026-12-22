import Mathlib

namespace L412
open Matrix
variable {n : Type} [Fintype n] [DecidableEq n]

-- Exact block invariant without an inverse assumption on either mass.
theorem fullDet (D R : Matrix n n ℂ) :
    (fromBlocks (0 : Matrix n n ℂ) D Dᵀ R).det ^ 2 = D.det ^ 4 := by
  let Z : Matrix n n ℂ := 0
  let I : Matrix n n ℂ := 1
  let S := fromBlocks Z I I Z
  let M := fromBlocks Z D Dᵀ R
  have hS : S * S = 1 := by
    simp only [S, Z, I, fromBlocks_multiply, zero_mul, mul_zero, one_mul,
      zero_add, add_zero, fromBlocks_one]
  have hM : S * M = fromBlocks Dᵀ R Z D := by
    simp only [S, M, Z, I, fromBlocks_multiply, zero_mul, mul_zero,
      one_mul, zero_add, add_zero]
  have hs : S.det * S.det = 1 := by rw [← det_mul, hS, det_one]
  have hm : S.det * M.det = D.det * D.det := by
    rw [← det_mul, hM]
    simp only [Z, det_fromBlocks_zero₂₁, det_transpose]
  change M.det ^ 2 = D.det ^ 4
  calc
    _ = (S.det*S.det)*M.det^2 := by rw [hs, one_mul]
    _ = (S.det*M.det)^2 := by ring
    _ = _ := by rw [hm]; ring

-- Congruence alone cannot create a new rank from an outer product.
omit [DecidableEq n] in
theorem rankOne (u : Matrix n (Fin 1) ℂ) (G : Matrix n n ℂ) :
    Gᵀ * (u * uᵀ) * G = (Gᵀ * u) * (Gᵀ * u)ᵀ := by
  simp only [transpose_mul, transpose_transpose, Matrix.mul_assoc]

theorem amgm (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    27*(a*b*c) ≤ (a+b+c)^3 := by
  have h : 0 ≤ (a+b-2*c)^2*(4*(a+b)+c) + 27*c*(a-b)^2 := by positivity
  linarith

theorem tail (x y r e : ℝ) (h : 0 ≤ x+y) (hc : x + y ≤ e) (ht : e ≤ r) :
    4*x*y ≤ r^2 := by
  have u : x+y ≤ r := hc.trans ht
  have g := mul_le_mul_of_nonneg_left u h
  have f := mul_le_mul_of_nonneg_right u (h.trans u)
  nlinarith [sq_nonneg (x-y)]

theorem normalize (r x t k : ℝ) (ht : t ≤ k*x) (hr : x - k*x ≤ r)
    (hl : 0 ≤ k) (hh : k < 1) :
    t ≤ k/(1-k)*r := by
  rw [div_mul_eq_mul_div, le_div_iff₀ (by linarith : 0 < 1-k)]
  calc
    _ ≤ k*x*(1-k) := mul_le_mul_of_nonneg_right ht (by linarith)
    _ = k*(x-k*x) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hr hl

-- Two rank-one outer products can fill both projected directions.
theorem crossed (a b c d : ℂ) :
    (2*a*c)*(2*b*d)-(a*d+b*c)^2 = -(a*d-b*c)^2 := by ring

#print axioms fullDet
#print axioms rankOne
#print axioms amgm
#print axioms tail
#print axioms normalize
#print axioms crossed
end L412
