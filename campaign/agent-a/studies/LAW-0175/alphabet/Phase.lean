import Std
namespace Phase
set_option maxHeartbeats 800000
-- Common-denominator central sums and patches, + and - are labels.
theorem central (x y t u r : Int) :
    ((r+t+x)^2+(u+y)^2) - ((r+t-x)^2+(u-y)^2) =
      ((1+1)+(1+1))*(x*r+x*t+y*u) := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega
theorem radial (x y t u : Int) :
    (x^2+y^2)*(t^2+u^2) - (x*t+y*u)^2 = (x*u-y*t)^2 := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega
theorem cancellation (a b c : Int) : (a+b)-(b+c)=a-c := by omega
theorem cocycle (x y z : Int) : (x-y)+(y-z)=x-z := by omega
theorem variance (h a : Int) :
    h^2 - ((1+1)+(1+1))*a*(h-a) = (h-(1+1)*a)^2 := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega
theorem separation (s n : Int) (k : 0<n) (h : 100*s≥99*n) :
    90000*s - 2500*n > 86315*n := by omega
#print axioms central
#print axioms radial
#print axioms cancellation
#print axioms cocycle
#print axioms variance
#print axioms separation
end Phase
