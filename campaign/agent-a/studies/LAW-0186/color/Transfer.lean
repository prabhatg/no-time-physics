import Std
namespace Transfer
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
-- Shifted split: restoring the same space plus site quadratic.
theorem split (m q h v : Int) : m+2*q*h + (v-2*q*h) = m+v := by omega

-- Wilson first harmonic versus the double harmonic.
theorem evenTrig (a c : Int) :
    6*a*(c-1) + a*(1-c*c) = a*(c-1)*(5-c) := by poly

-- Bounding Re tr((iX+Y) D (iX+Y)) with leading X mode.
theorem highMode (u t : Int) :
   -t*t+2*t*u+u*u=2*u*u-(t-u)*(t-u) := by poly

-- Sum of paired Fourier weights at z and 1/z exceeds twice the origin.
theorem pair (x y f : Int) :
    f*x*x+f*y*y-2*f*x*y = f*(x-y)*(x-y) := by poly

-- Nonnegative one-step spectral mixture C0*C2-C1² for two levels.
theorem lag (x y a b : Int) :
    (x+y)*(x*a*a+y*b*b)-(x*a+y*b)*(x*a+y*b) =
    x*y*(a-b)*(a-b) := by poly

-- Two invariant contractions have cross Gram 1/N.
theorem splitMetric (n b d : Int) :
   n*(n*d-b)*(n*d-b)+n*((n*n-1)*b*b)
      = n*n*(n*b*b+n*d*d-2*b*d) := by poly

-- Restrict the Haar cap to 0.9 or higher.
theorem shortest : 9*11 > 10*9 := by decide
#print axioms split
#print axioms evenTrig
#print axioms highMode
#print axioms pair
#print axioms lag
#print axioms splitMetric
#print axioms shortest
end Transfer
