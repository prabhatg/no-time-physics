import Std
namespace Star

-- Opening a common photon channel requires the two diagonal costs.
theorem bath (x y a b : Int) :
    (a*x - b*y)*(a*x - b*y) =
      a*a*(x*x)+b*b*(y*y) - 2*(a*b*(x*y)) := by
  rw [show (2:Int)=1+1 by decide, Int.add_mul, Int.one_mul]
  simp only [Int.add_mul,Int.mul_add,Int.mul_sub,Int.sub_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

-- Complete a bath oscillator square without division.
theorem eliminate (a b v : Int) :
    a*(a*b*b+2*v*b)+v*v=(a*b+v)*(a*b+v) := by
  rw [show (2:Int)=1+1 by decide, Int.add_mul (1:Int) 1, Int.one_mul]
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm,Int.mul_comm]
  omega

-- Difference of reciprocal denominators after adding the spectator.
theorem cluster (a e t x : Int) :
    a+t+x-(e+x)=a+t-e := by omega

-- Sign of finite difference of the Schur map after clearing both denominators.
theorem decreasing (b d e z : Int) :
    z*z*(b-e)-z*z*(b-d)=z*z*(d-e) := by
  simp only [Int.mul_sub]
  omega

-- Norm bound for both sheets when projected photon coordinates are bounded.
theorem overlap (p n b c r : Nat)
    (pbound : 1000*b ≤ r*p) (nbound : 1000*c ≤ r*n) :
    1000*(p+n+b+c) ≤ (1000+r)*(p+n) := by
  simp only [Nat.mul_add,Nat.add_mul]
  omega

-- Min-max margin after restoring a norm-bounded omitted block.
theorem margin (gap penalty rest : Nat)
    (strict : penalty + rest < gap) : rest < gap-penalty := by omega

#print axioms bath
#print axioms eliminate
#print axioms cluster
#print axioms decreasing
#print axioms overlap
#print axioms margin
end Star
