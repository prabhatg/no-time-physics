import Std
namespace Passive
-- Cleared finite weights and finite values on three waves.
theorem infimum (a b u v w x y : Int) (ha : a≥0) (hb : b≥0)
    (hc : (a+b)*v ≥ a*u+b*w) (hl : u≥x) (hr : w≥y) :
    (a+b)*v ≥ a*x+b*y := by
  have i := Int.mul_le_mul_of_nonneg_left hl ha
  have j := Int.mul_le_mul_of_nonneg_left hr hb
  omega

theorem forced (mid ends gap h k : Int) (hm : mid ≤ h)
    (he : ends ≥ k) (hg : gap > h-k) : mid-ends < gap := by omega

theorem minMass (a p m n : Int) (k : a>m*n) (lo : a ≤ m*p)
    (u : m≥0) : p>n := by
  by_cases e : p≤n
  · have := Int.mul_le_mul_of_nonneg_left e u
    omega
  · omega
#print axioms infimum
#print axioms forced
#print axioms minMass
end Passive
