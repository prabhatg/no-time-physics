import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Polar

-- K is electronic permittivity, d is ionic. u is ionic piezo, v clamped.
theorem boundaries (K d u v : ℝ) (hk : 0 < K) (hd : 0 < d) :
    u^2/d + v^2/K - (u+v)^2/(K+d) = (u*K-v*d)^2/(d*K*(K+d)) := by
  have hs : 0 < K + d := by linarith
  field_simp
  ring

theorem rank_one (z g k : ℝ) (hk : 0 < k) :
    (z*g/k)^2 = (z^2/k) * (g^2/k) := by
  field_simp
  ring

theorem hidden (a b c d : ℝ) :
    (a*c+b*d)^2 ≤ (a^2+b^2)*(c^2+d^2) := by
  nlinarith [sq_nonneg (a*d-b*c)]

theorem longitudinal (k K m z w : ℝ)
    (h : (k-m*w^2)*K + z^2 = 0) :
    m*w^2*K = k*K + z^2 := by linarith

theorem electricalNull (K d u v : ℝ)
    (h : u*K = v*d) : (u*K-v*d)^2 = 0 := by rw [h]; ring

theorem translation (a b h : ℝ) (ha : a+b=0) : a*h+b*h = 0 := by
  rw [← add_mul, ha, zero_mul]

#print axioms boundaries
#print axioms rank_one
#print axioms hidden
#print axioms longitudinal
#print axioms electricalNull
#print axioms translation
end Polar
