import Std
namespace Trace183
-- Clear denominators for x=exp(-E), y=x^12, a=x^t, b=x^(12-t).
-- C12(t) = C24(t) + C24(12-t) for one unchanged residue.
theorem folding (a b y : Int) :
    (a + b*y + (b + a*y))*(1-y) = (a+b)*(1-y*y) := by
  have h : a + b*y + (b + a*y) = (a+b)*(1+y) := by
    rw [Int.mul_add,Int.mul_one,Int.add_mul]
    omega
  have k : (1+y)*(1-y) = 1-y*y := by
    rw [Int.mul_sub,Int.mul_one,Int.add_mul,Int.one_mul]
    omega
  rw [h,Int.mul_assoc,k]
#print axioms folding
end Trace183
