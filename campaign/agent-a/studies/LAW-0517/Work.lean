import Mathlib
namespace L517

-- n is conserved particle number per volume. X is the excess rest energy density.
theorem work (X : ℝ → ℝ) (n m : ℝ) :
    n*(m+deriv X n) - (m*n + X n) = n*deriv X n - X n := by ring

theorem transverse (n X d : ℝ) (hn : 0 < n) (hX : 0 < X)
    (h : -1+n*d/X = -1) : d = 0 := by
  have a : n*d/X = 0 := by linarith
  exact (mul_eq_zero.mp ((div_eq_zero_iff.mp a).resolve_right hX.ne')).resolve_left hn.ne'

theorem pressure_deriv (X : ℝ → ℝ) (n q : ℝ) (h : HasDerivAt X 0 n)
    (k : HasDerivAt (deriv X) q n) :
    HasDerivAt (fun t => t * deriv X t - X t) (n*q) n := by
  have a := ((hasDerivAt_id' n).mul k).sub h
  simpa only [h.deriv, mul_zero, one_mul, zero_add, sub_zero] using a

theorem slope (X : ℝ → ℝ) (n q : ℝ) (hp : 0 < X n)
    (h : HasDerivAt X 0 n) (k : HasDerivAt (deriv X) q n) :
    HasDerivAt (fun t => -1 + t * deriv X t / X t) (n*q/X n) n := by
  have a := (((hasDerivAt_id' n).mul k).div h hp.ne').const_add (-1)
  convert a using 1
  rw [h.deriv]
  field_simp
  <;> ring

-- d/d log a = -3 n d/dn. The denominator d(mn+X)/dn is m at the crossing.
theorem crossing (X : ℝ → ℝ) (n m q : ℝ) (hn : 0 < n) (hm : 0 < m)
    (hp : 0 < X n) (h : HasDerivAt X 0 n) (k : HasDerivAt (deriv X) q n)
    (up : 0 < -3*n*deriv (fun t => -1 + t * deriv X t / X t) n) :
    deriv (fun t => t*deriv X t - X t) n / (m + deriv X n) < 0 := by
  rw [(slope X n q hp h k).deriv] at up
  rw [(pressure_deriv X n q h k).deriv, h.deriv, add_zero]
  apply div_neg_of_neg_of_pos _ hm
  by_contra! hq
  exact (not_lt.mpr (mul_nonpos_of_nonpos_of_nonneg
    (show -3*n ≤ 0 by linarith) (div_nonneg hq hp.le))) up

theorem visibility (s : ℝ) : 2*s/(1+s^2) ≤ 1 := by
  rw [div_le_iff₀ (by positivity : (0:ℝ)<1+s^2)]
  nlinarith [sq_nonneg (s-1)]

theorem equation (s : ℝ) (hs : 0 < s) :
    (s^2*((1-s^2)/(s*(1+s^2)^2))-2*s/(1+s^2))/(2*s/(1+s^2)) =
    -(1+3*s^2)/(2*(1+s^2)) := by
  field_simp
  <;> ring

theorem peak : ((3:ℝ)-6-1)/(2*1*(1+1)^3) = -1/4 := by norm_num

theorem coherence (c s : ℝ) (h : c^2+s^2=1) : s^2 ≤ 2*(1-c) := by
  nlinarith [sq_nonneg (1-c)]

theorem finite (k : ℕ) : (1:ℝ) - (1/2:ℝ)^k < 1 := by
  exact sub_lt_self _ (by positivity)

theorem dilution (s t : ℝ) (hs : 0 < s) (ht : s < t) :
    2/(t*(1+t^2)) < 2/(s*(1+s^2)) := by
  have hp : 0 < t := lt_trans hs ht
  apply div_lt_div_of_pos_left (by norm_num) (by positivity)
  have u : 1+s^2 < 1+t^2 := by nlinarith
  exact lt_trans (mul_lt_mul_of_pos_right ht (by positivity : (0:ℝ) < 1+s^2)) (mul_lt_mul_of_pos_left u hp)

end L517
#print axioms L517.work
#print axioms L517.transverse
#print axioms L517.pressure_deriv
#print axioms L517.slope
#print axioms L517.crossing
#print axioms L517.visibility
#print axioms L517.equation
#print axioms L517.peak
#print axioms L517.coherence
#print axioms L517.finite
#print axioms L517.dilution
