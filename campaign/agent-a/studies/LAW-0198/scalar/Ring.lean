import Std
namespace Ring

-- Let T^2=-I and RTR=T⁻¹. Thus T maps either reflection parity
-- to the other one. r and s are parity amplitudes in a real plane.
theorem translation (r s : Int) :
    (-s)*(-s)+r*r = r*r+s*s := by rw [Int.neg_mul,Int.mul_neg,Int.neg_neg,Int.add_comm]

-- odd split on a four-site ring. Every allocation costs at least C0+C1.
def c (a b d : Int) (n : Nat) : Int :=
  if n=0 then a else if n=2 then d else b

theorem split (a b d : Int) (h : a ≤ d) (n : Nat) (hn : n<4) :
    a+b ≤ c a b d n + c a b d ((5-n)%4) := by
  unfold c
  repeat' split
  all_goals omega

-- Young credit per hopping edge in integral coordinates.
theorem edge (x y : Int) : 2*x*y ≤ x*x+y*y := by
  have h : 0 ≤ (x-y)*(x-y) := by
    by_cases hp : 0 ≤ x-y
    · exact Int.mul_nonneg hp hp
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x] at h
  have he : 2*x*y = 2*(x*y) := by rw [Int.mul_assoc]
  omega

-- total squared amplitude N. The row budget is 4 spin flips, 16 oriented
-- charge moves and four Ising links. Δ ≥ h makes the density cost nonnegative.
theorem floor8 (N spin hops zz density : Int)
    (hs : -4*N ≤ spin) (hh : -16*N ≤ hops)
    (hz : -4*N ≤ zz) (hd : 0 ≤ density) :
    -164*N ≤ 8*(spin+hops+density)+zz := by omega

-- Residual of a symmetric Gram approximation bounded by 2 ticks.
theorem residual (N gram block norm : Int)
    (hg : 0≤gram) (hw : N≤norm)
    (he : gram-(block+3*norm) < 2*N) : 0 < block+5*norm := by omega

#print axioms translation
#print axioms split
#print axioms edge
#print axioms floor8
#print axioms residual
end Ring
