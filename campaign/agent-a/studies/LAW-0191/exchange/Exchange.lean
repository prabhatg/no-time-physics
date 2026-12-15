import Std
namespace Exchange
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Identities apply over rationals by clearing denominators.
theorem transverse (s y z : Int) :
  (s-y)-(s*z-y)=s*(1-z) := by poly

theorem staticGain (z t : Int) :
  ((1-z)*(1-z+z*t)+z*t) - (1-z+z*t)*(1-z+z*t)
    = z*z*t*(1-t) := by poly

theorem angleUpper (z t : Int) :
  4*(3-2*z)*(3-2*z)*(3-2*z)-
       27*(2-z-z*t)*(2-z-z*t)*(1-z+z*t)
   = z*z*(3*t-1)*(3*t-1)*(9-3*t*z-5*z) := by poly

theorem inverseSquare (x a : Int) :
   a*a*a-(3*a-2*x)*x*x = (x-a)*(x-a)*(2*x+a) := by poly

theorem radial (a b t : Int) :
    a*(a*t*t-2*b*t)+b*b=(a*t-b)*(a*t-b) := by poly

theorem templeStep (x y z q : Int) :
    (x-y)*(x-z)=(x-q)*(x-q)+(x-q)*(2*q-y-z)+(q-y)*(q-z) := by poly

theorem recoilSlope (a m f b d : Int) :
  4*m*(8*f*a*a*a+5*b+3*a*d)-6*a*a =
  16*a*a*(f*(2*m*a)-1) + 10*(2*m*b+a*a)+12*m*a*d := by poly

theorem quadraticGap (E e M m : Int) :
    (2*E-e)*(2*E-e)-(2*M-m)*(2*M-m)
    = 4*(E*E-M*M)-4*(E*e-M*m)+e*e-m*m := by poly

theorem stableSum (e1 e2 v1 v2 x y : Int)
    (k : x ≤ e1-v1) (l : y ≤ e2-v2) :
    x+y ≤ e1+e2-(v1+v2) := by omega

theorem separation (a b c : Int) (t : 100*a>101*b) (u : c≥a) :
    100*c>101*b := by omega
#print axioms angleUpper
#print axioms inverseSquare
#print axioms templeStep
theorem virialScale (T V : Int) :
    4*T*(T+V)+V*V=(2*T+V)*(2*T+V) := by poly
end Exchange
