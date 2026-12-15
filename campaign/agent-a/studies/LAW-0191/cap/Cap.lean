import Std
set_option exponentiation.threshold 500
namespace Cap
-- Common-denominator forms. R clears a Lipschitz constant c.
theorem contract (R c z b : Nat) (h : R*z ≤ b+c*z) :
  (R-c)*z ≤ b := by
  rw [Nat.sub_mul]
  omega
theorem wick (x y a b d e L : Nat)
    (hu : a ≤ L) (hv : y ≤ L)
    (hx : x ≤ a+d) (hy : y ≤ b+e) :
    x*y ≤ a*b+d*L+e*L := by
  calc
    x*y ≤ (a+d)*y := Nat.mul_le_mul_right _ hx
    _ = a*y+d*y := Nat.add_mul ..
    _ ≤ (b+e)*a+d*L := by
      rw [Nat.mul_comm a]
      exact Nat.add_le_add (Nat.mul_le_mul_right _ hy) (Nat.mul_le_mul_left _ hv)
    _ ≤ a*b+d*L+e*L := by
      rw [Nat.add_mul, Nat.mul_comm b]
      have := Nat.mul_le_mul_left e hu
      omega

theorem budget (a b r s : Nat) (h : r ≤ a+b) (hs : a+b < s) : r < s :=
  Nat.lt_of_le_of_lt h hs
theorem capped_amplitude : 49*(8*80^4+49*1000000) < 67*(8*80^4-49*1000000) := by decide
theorem contraction_at_one_million : 49*1000000 < 8*80^4 := by decide
theorem rare_exponent : 7*10000*2600 ≤ (14*2600-30400)*31000 := by decide
theorem decay : (20000+5200+676)*31 > 40*20000 := by decide
-- Stronger rational certificate at m=.0125, N=10^6. Use A<67, B<3×10^12.
theorem weight : (67*31^384*2^322+3*10^12*40^384)*10^40 < 40^384*2^322 := by decide
#print axioms weight
end Cap
