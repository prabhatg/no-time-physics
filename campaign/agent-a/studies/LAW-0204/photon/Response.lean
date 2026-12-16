import Std
namespace Response

-- Variables integer after multiplying through by positive common denominators.
theorem fraction (kept total T s : Int) (h : 0 ≤ kept) (j : kept ≤ total) :
    kept*(T-s) ≤ (if s ≤ T then total else 0)*(T-s) := by
  split
  · exact Int.mul_le_mul_of_nonneg_right j (by omega)
  · exact Int.mul_le_mul_of_nonpos_right h (by omega)

theorem dual (Q T s : Int) :
    T*(s+Q) - s*(T+Q) = Q*(T-s) := by
  simp only [Int.mul_add,Int.mul_sub,Int.mul_comm]
  omega

-- Positive Maxwell addition is affine in the inverse photon response.
theorem unchanged (l m r a Q d : Int) :
    (l+a*(Q-d))+(r+a*(Q+d))-2*(m+a*Q) = l+r-2*m := by
  simp only [Int.mul_add,Int.mul_sub]
  omega

theorem tower (s d : Int) (h : s = 2*d) :
    5*(s+4*d) = 6*(s+3*d) := by omega

-- A separately positive electromagnetic coupling cannot cancel with opposite charge.
theorem noCancel (s d : Int) (_a : s ≥ 0) (b : d ≥ 0) (c : s+d > 0) :
    s+4*d > 0 := by omega

#print axioms fraction
#print axioms dual
#print axioms unchanged
#print axioms tower
#print axioms noCancel
end Response
