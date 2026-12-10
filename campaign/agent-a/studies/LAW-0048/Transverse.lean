import Std

namespace Transverse

/- a/n and b/n are the two axial C values. z/(n*n) is the
   signed angular term. The squared response is Q(c)=2c²−1. -/
def sqC (a n : Int) : Int := 2*a*a - n*n

theorem linearClosure (a b z : Int) :
    (a*b + z) + (a*b - z) = 2*(a*b) := by omega

theorem squareClosure (a b z n : Int) :
    sqC (a*b+z) (n*n) + sqC (a*b-z) (n*n) - 2*sqC a n*sqC b n =
    -4*((a*a-n*n)*(b*b-n*n)-z*z) := by
  have twice (d : Int) : 2*d = d+d := by omega
  have four (d : Int) : -4*d = -((d+d)+(d+d)) := by omega
  unfold sqC
  simp only [twice, four]
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.neg_mul,
    Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

theorem squareNegative (a b z n : Int)
    (hn : z*z < (a*a-n*n)*(b*b-n*n)) :
    sqC (a*b+z) (n*n) + sqC (a*b-z) (n*n) < 2*sqC a n*sqC b n := by
  have h := squareClosure a b z n
  omega

/- C(p/q) = (p²+q²) / (2pq), with p,q positive. -/
def top (p q : Int) := p*p + q*q
def bot (p q : Int) := 2*p*q

theorem squareResponse (p q : Int) :
    sqC (top p q) (bot p q) = 2*top (p*p) (q*q) := by
  have twice (d : Int) : 2*d = d+d := by omega
  unfold sqC top bot
  simp only [twice]
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

def right (p q r s u v : Int) : Prop :=
    top p q * top r s * bot u v = top u v * bot p q * bot r s

theorem nominal : right 17 11 15 8 24 11 := by unfold right; decide
theorem alternative : right 11 3 4 1 33 4 := by unfold right; decide

/- At a single real-amplitude contact the sign change on the
   two-quantum component leaves its survival probability invariant. -/
theorem signRecord (t : Int) (h : 0 < t*t) :
    (-(t*t)) * (-(t*t)) = (t*t)*(t*t) ∧ -(t*t) ≠ t*t := by
  exact ⟨Int.neg_mul_neg _ _, by omega⟩

end Transverse
