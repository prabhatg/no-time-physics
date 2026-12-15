import Std

namespace InducedRecoil

-- Gauge Ward identity, with the two time orders cleared.
theorem ward (x y : Int) :
    (x+y)*(y-x)=y*y-x*x := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_sub,Int.sub_mul,Int.mul_comm]
  omega

-- A charged oscillator at rest. The last term survives the two orders.
theorem rest (o y : Int) :
    y*((o+y)*(o+y)-1) - (y*y-1)*(o+y) = y*o*(o+y)+o := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_add,Int.add_mul,Int.mul_one,Int.one_mul,
             Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
  omega

-- Cleared Euclidean-to-equal-time bound, in arbitrary common rational ticks.
theorem spectral (o t y : Int) :
    (o*o + t*t) - 2*(o+y)*(t-y) = (o-t+y)*(o-t+y)+y*y := by
  rw [show (2:Int)=1+1 by decide, Int.add_mul, Int.one_mul]
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_add,Int.add_mul,
             Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
  omega

theorem square (a : Int) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have hx : 0 ≤ -a := by omega
    simpa only [Int.neg_mul,Int.mul_neg,Int.neg_neg] using Int.mul_nonneg hx hx

theorem moment (o t y : Int) :
    2*(o+y)*(t-y) ≤ o*o + t*t := by
  have h := spectral o t y
  have h1 := square (o-t+y)
  have h2 := square y
  omega

#print axioms ward
#print axioms rest
#print axioms spectral
#print axioms moment
end InducedRecoil
