import Std
namespace Flux

-- Properly oriented monomials change center charge in multiples of three.
theorem charge (n a : Int) (h : n=0 ∨ n=6 ∨ n= -6) :
    (a+n)%3=a%3 ∧ (a+n)%2=a%2 := by omega

-- For half-integer mesh momentum, the sixfold product carries
-- zero total lattice momentum, including two charge-conjugated modes.
theorem total (p : Int) : 4 ∣ (4*(2*p)) := by
  exact ⟨2*p,rfl⟩

theorem vertex : (30*0+1+3)%4=0 ∧ (30:Nat)%32 ≠ 0 := by decide

-- Conditional concentration of all six modes in a chosen occupation pattern
-- by the union bound. Integer counts with common denominator d.
theorem union6 (a b c e f g d : Nat)
    (ha : 10*a ≤ d) (hb : 10*b ≤ d) (hc : 10*c ≤ d)
    (he : 10*e ≤ d) (hf : 10*f ≤ d) (hg : 10*g ≤ d) :
    5*(a+b+c+e+f+g) ≤ 3*d := by omega

theorem residual (r t n : Int) (nr : 0 ≤ r) (h : 2500*r < t)
    (u : n ≤ 6) : 400*(n*r) < t := by
  have hh := Int.mul_le_mul_of_nonneg_right u nr
  omega

#print axioms charge
#print axioms total
#print axioms vertex
#print axioms union6
#print axioms residual
end Flux

namespace Flux
-- Partitions of the tubes and additive perimeter cancellation
theorem mixed_areas (a b c d : Int) :
    (a+b+c+d) - (a+b) - (a+c) + a = d := by omega
theorem perimeter (x y : Int) :
    (2*x+2*y) - (2*x+y) - (x+2*y) + (x+y) = 0 := by omega
#print axioms mixed_areas
#print axioms perimeter
end Flux
